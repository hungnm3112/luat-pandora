import os
import sys
import json
import shutil
import sqlite3
import tempfile
import zipfile

EXCLUDE_BRAIN_EXTS = {'.webm', '.mp4', '.webp', '.heapsnapshot', '.db-wal', '.db-shm', '.bak'}
PROJECT_KEYWORD = 'luat-pandora'


def log(msg: str):
    print(msg, flush=True)


def read_varint(buf: bytes, idx: int):
    res, shift = 0, 0
    while True:
        b = buf[idx]
        idx += 1
        res |= (b & 0x7F) << shift
        if not (b & 0x80):
            return res, idx
        shift += 7


def encode_varint(val: int) -> bytes:
    out = bytearray()
    while True:
        b = val & 0x7F
        val >>= 7
        if val:
            out.append(b | 0x80)
        else:
            out.append(b)
            break
    return bytes(out)


def parse_proto_map(buf: bytes) -> dict:
    entries = {}
    i = 0
    n = len(buf)
    while i < n:
        if buf[i] != 0x0A:
            raise ValueError(f"Unexpected protobuf tag {buf[i]} at offset {i}")
        ln, i = read_varint(buf, i + 1)
        chunk = buf[i:i + ln]
        i += ln
        if len(chunk) >= 38 and chunk[0] == 0x0A and chunk[1] == 0x24:
            cid = chunk[2:38].decode('utf-8')
            entries[cid] = chunk
    return entries


def build_proto_map(entries: dict) -> bytes:
    out = bytearray()
    for chunk in entries.values():
        out.append(0x0A)
        out.extend(encode_varint(len(chunk)))
        out.extend(chunk)
    return bytes(out)


def snapshot_sqlite_lockfree(src_db_path: str, dst_db_path: str):
    """Copy .db (+ .db-wal/.db-shm if present) to an isolated temp folder first so we NEVER block on live SQLite locks."""
    os.makedirs(os.path.dirname(dst_db_path), exist_ok=True)
    if os.path.exists(dst_db_path):
        os.remove(dst_db_path)

    with tempfile.TemporaryDirectory() as stage_dir:
        base_name = os.path.basename(src_db_path)
        staged_db = os.path.join(stage_dir, base_name)
        shutil.copy2(src_db_path, staged_db)
        for ext in ('-wal', '-shm'):
            if os.path.exists(src_db_path + ext):
                shutil.copy2(src_db_path + ext, staged_db + ext)

        conn = sqlite3.connect(staged_db, timeout=3.0)
        try:
            conn.execute("PRAGMA wal_checkpoint(FULL)")
            escaped = dst_db_path.replace("'", "''")
            conn.execute(f"VACUUM INTO '{escaped}'")
        finally:
            conn.close()


def discover_project_conversations(clean_summaries_db: str):
    conn = sqlite3.connect(clean_summaries_db, timeout=3.0)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute("SELECT * FROM conversation_summaries").fetchall()
        matched_ids = set()
        for r in rows:
            w = (r['workspace_uris'] or '').lower()
            if PROJECT_KEYWORD in w:
                matched_ids.add(r['conversation_id'])

        changed = True
        while changed:
            changed = False
            for r in rows:
                cid = r['conversation_id']
                pid = r['parent_conversation_id'] or ''
                if pid in matched_ids and cid not in matched_ids:
                    matched_ids.add(cid)
                    changed = True

        col_names = [d[0] for d in conn.execute("SELECT * FROM conversation_summaries LIMIT 0").description]
        fts_cols = [d[0] for d in conn.execute("SELECT * FROM conversations_fts LIMIT 0").description]
        return sorted(matched_ids), col_names, fts_cols
    finally:
        conn.close()


def cmd_pack(ag_dir: str, zip_path: str):
    summaries_db = os.path.join(ag_dir, 'conversation_summaries.db')
    proto_pb = os.path.join(ag_dir, 'agyhub_summaries_proto.pb')

    if not os.path.exists(summaries_db):
        log(f"[Loi] Khong tim thay {summaries_db}")
        sys.exit(1)

    with tempfile.TemporaryDirectory() as tmpdir:
        log("[1/4] Dang doc chi muc hoi thoai (lock-free snapshot)...")
        backup_tpl = os.path.join(tmpdir, 'summaries_template.db')
        snapshot_sqlite_lockfree(summaries_db, backup_tpl)

        cids, col_names, fts_cols = discover_project_conversations(backup_tpl)
        if not cids:
            log(f"[Loi] Khong tim thay cuoc hoi thoai nao thuoc project '{PROJECT_KEYWORD}'!")
            sys.exit(1)

        log(f"      -> Phat hien {len(cids)} luong chat cua '{PROJECT_KEYWORD}': {', '.join(cids)}")

        proto_subset = {}
        if os.path.exists(proto_pb):
            all_proto = parse_proto_map(open(proto_pb, 'rb').read())
            for cid in cids:
                if cid in all_proto:
                    proto_subset[cid] = all_proto[cid].hex()

        tconn = sqlite3.connect(backup_tpl, timeout=3.0)
        try:
            placeholders = ','.join('?' for _ in cids)
            tconn.execute(f"DELETE FROM conversation_summaries WHERE conversation_id NOT IN ({placeholders})", tuple(cids))
            tconn.execute(f"DELETE FROM conversations_fts WHERE conversation_id NOT IN ({placeholders})", tuple(cids))
            tconn.execute("UPDATE conversation_summaries SET status='CASCADE_RUN_STATUS_IDLE', not_fully_idle=0")
            tconn.commit()
            tconn.execute("VACUUM")
        finally:
            tconn.close()

        export_db = os.path.join(tmpdir, 'meta_export.db')
        econn = sqlite3.connect(export_db)
        try:
            econn.execute("CREATE TABLE meta (k TEXT PRIMARY KEY, v TEXT)")
            econn.execute("INSERT INTO meta VALUES ('col_names', ?)", (json.dumps(col_names),))
            econn.execute("INSERT INTO meta VALUES ('fts_cols', ?)", (json.dumps(fts_cols),))
            econn.execute("INSERT INTO meta VALUES ('proto_subset', ?)", (json.dumps(proto_subset),))
            econn.commit()
        finally:
            econn.close()

        log("[2/4] Dang chot du lieu SQLite cua tung luong chat...")
        conv_tmp = os.path.join(tmpdir, 'conversations')
        os.makedirs(conv_tmp, exist_ok=True)
        for cid in cids:
            src_conv = os.path.join(ag_dir, 'conversations', f'{cid}.db')
            if os.path.exists(src_conv):
                snapshot_sqlite_lockfree(src_conv, os.path.join(conv_tmp, f'{cid}.db'))
                sz_mb = os.path.getsize(os.path.join(conv_tmp, f'{cid}.db')) / (1024 * 1024)
                log(f"      -> {cid}.db ({sz_mb:.2f} MB)")

        log("[3/4] Dang nen tep Antigravity-Chat-Sync.zip (bo qua video/recording nang)...")
        os.makedirs(os.path.dirname(os.path.abspath(zip_path)), exist_ok=True)
        abs_zip = os.path.abspath(zip_path)
        brain_file_count = 0
        with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            zf.write(export_db, 'meta_export.db')
            zf.write(backup_tpl, 'summaries_template.db')

            for fn in os.listdir(conv_tmp):
                zf.write(os.path.join(conv_tmp, fn), f'conversations/{fn}')

            for cid in cids:
                brain_src = os.path.join(ag_dir, 'brain', cid)
                if os.path.isdir(brain_src):
                    for root, dirs, files in os.walk(brain_src):
                        dirs[:] = [d for d in dirs if d not in ('scratch', 'tasks')]
                        for f in files:
                            ext = os.path.splitext(f)[1].lower()
                            if ext in EXCLUDE_BRAIN_EXTS:
                                continue
                            full_p = os.path.join(root, f)
                            if os.path.abspath(full_p) == abs_zip:
                                continue
                            rel_p = os.path.relpath(full_p, ag_dir).replace('\\', '/')
                            zf.write(full_p, rel_p)
                            brain_file_count += 1

        size_mb = os.path.getsize(zip_path) / (1024 * 1024)
        log(f"[4/4] Dong goi hoan tat ({brain_file_count} tep brain, tong dung luong {size_mb:.2f} MB): {zip_path}")


def cmd_unpack(ag_dir: str, zip_path: str):
    if not os.path.exists(zip_path):
        log(f"[Loi] Khong tim thay file goi dong bo: {zip_path}")
        sys.exit(1)

    os.makedirs(os.path.join(ag_dir, 'conversations'), exist_ok=True)
    os.makedirs(os.path.join(ag_dir, 'brain'), exist_ok=True)

    with tempfile.TemporaryDirectory() as tmpdir:
        log("[1/3] Dang giai nen goi du lieu hoi thoai...")
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(tmpdir)

        meta_db = os.path.join(tmpdir, 'meta_export.db')
        tpl_db = os.path.join(tmpdir, 'summaries_template.db')

        mconn = sqlite3.connect(meta_db)
        meta = dict(mconn.execute("SELECT k, v FROM meta").fetchall())
        mconn.close()

        col_names = json.loads(meta['col_names'])
        fts_cols = json.loads(meta['fts_cols'])
        proto_subset = {k: bytes.fromhex(v) for k, v in json.loads(meta['proto_subset']).items()}

        log("[2/3] Dang chep database hoi thoai va thu muc brain...")
        conv_src_dir = os.path.join(tmpdir, 'conversations')
        restored_cids = []
        if os.path.isdir(conv_src_dir):
            for fn in os.listdir(conv_src_dir):
                if fn.endswith('.db'):
                    cid = fn[:-3]
                    restored_cids.append(cid)
                    for wal_ext in ('', '-wal', '-shm'):
                        target_f = os.path.join(ag_dir, 'conversations', f'{cid}.db{wal_ext}')
                        if os.path.exists(target_f):
                            os.remove(target_f)
                    shutil.copy2(os.path.join(conv_src_dir, fn), os.path.join(ag_dir, 'conversations', fn))

        brain_src_dir = os.path.join(tmpdir, 'brain')
        if os.path.isdir(brain_src_dir):
            for cid in os.listdir(brain_src_dir):
                src_b = os.path.join(brain_src_dir, cid)
                dst_b = os.path.join(ag_dir, 'brain', cid)
                if os.path.isdir(src_b):
                    shutil.copytree(src_b, dst_b, dirs_exist_ok=True)

        log("[3/3] Dang gop chi muc History (giu nguyen 100% cac du an khac tren may nay)...")
        target_summaries_db = os.path.join(ag_dir, 'conversation_summaries.db')
        if not os.path.exists(target_summaries_db):
            shutil.copy2(tpl_db, target_summaries_db)
        else:
            shutil.copy2(target_summaries_db, target_summaries_db + '.bak')
            sconn = sqlite3.connect(tpl_db, timeout=5.0)
            tconn = sqlite3.connect(target_summaries_db, timeout=5.0)
            try:
                cols_csv = ','.join(f'`{c}`' for c in col_names)
                qmarks = ','.join('?' for _ in col_names)
                rows = sconn.execute(f"SELECT {cols_csv} FROM conversation_summaries").fetchall()
                for r in rows:
                    tconn.execute(
                        f"INSERT OR REPLACE INTO conversation_summaries ({cols_csv}) VALUES ({qmarks})",
                        r,
                    )

                fcols_csv = ','.join(f'`{c}`' for c in fts_cols)
                fqmarks = ','.join('?' for _ in fts_cols)
                frows = sconn.execute(f"SELECT {fcols_csv} FROM conversations_fts").fetchall()
                for cid in restored_cids:
                    tconn.execute("DELETE FROM conversations_fts WHERE conversation_id = ?", (cid,))
                for fr in frows:
                    tconn.execute(
                        f"INSERT INTO conversations_fts ({fcols_csv}) VALUES ({fqmarks})",
                        fr,
                    )
                tconn.commit()
            finally:
                tconn.close()
                sconn.close()

        target_proto = os.path.join(ag_dir, 'agyhub_summaries_proto.pb')
        existing_proto = {}
        if os.path.exists(target_proto):
            shutil.copy2(target_proto, target_proto + '.bak')
            existing_proto = parse_proto_map(open(target_proto, 'rb').read())
        existing_proto.update(proto_subset)
        with open(target_proto, 'wb') as f:
            f.write(build_proto_map(existing_proto))

    log(f"[OK] Da khoi phuc thanh cong {len(restored_cids)} luong hoi thoai '{PROJECT_KEYWORD}'!")


if __name__ == '__main__':
    if len(sys.argv) != 4 or sys.argv[1] not in ('pack', 'unpack'):
        log("Usage: python -u sync_chat.py <pack|unpack> <antigravity_dir> <zip_path>")
        sys.exit(1)
    mode, ag_path, z_path = sys.argv[1], sys.argv[2], sys.argv[3]
    if mode == 'pack':
        cmd_pack(ag_path, z_path)
    else:
        cmd_unpack(ag_path, z_path)

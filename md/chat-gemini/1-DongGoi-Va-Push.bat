@echo off
chcp 65001 >nul
title 1-Click Dong Goi va Push Chat Antigravity (Luat Pandora)

tasklist /FI "IMAGENAME eq Antigravity.exe" 2>NUL | find /I "Antigravity.exe" >NUL
if "%ERRORLEVEL%"=="0" (
    echo [!] VUI LONG DONG HAN UNG DUNG ANTIGRAVITY TRUOC KHI CHAY FILE NAY
    echo     de SQLite luu tron ven tin nhan cuoi cung vao file .db!
    pause
    exit /b 1
)

set "SYNC_DIR=%~dp0"
set "REPO_ROOT=%~dp0..\.."
set "AG_DIR=%USERPROFILE%\.gemini\antigravity"

where python >nul 2>&1
if "%ERRORLEVEL%" NEQ "0" (
    echo [Loi] Khong tim thay Python trong PATH!
    pause
    exit /b 1
)

echo [*] Dang dong goi rieng cac luong hoi thoai cua project Luat Pandora...
python -u "%SYNC_DIR%sync_chat.py" pack "%AG_DIR%" "%SYNC_DIR%Antigravity-Chat-Sync.zip"
if "%ERRORLEVEL%" NEQ "0" (
    echo [Loi] Dong goi du lieu hoi thoai that bai!
    pause
    exit /b 1
)

echo.
echo [*] Dang day CLAUDE.md va toan bo thu muc md\ len GitHub...
cd /d "%REPO_ROOT%"
git add CLAUDE.md md/
git commit -m "chore(sync): dong goi va dong bo phien chat antigravity"
git push
if "%ERRORLEVEL%" NEQ "0" (
    echo [Loi] Git push that bai! Vui long kiem tra ket noi mang hoac quyen truy cap GitHub.
    pause
    exit /b 1
)

echo.
echo ======================================================================
echo [OK] HOAN TAT 100%%! Da luu Antigravity-Chat-Sync.zip va push len GitHub.
echo      Ban co the tat may di ngu ngon!
echo ======================================================================
pause

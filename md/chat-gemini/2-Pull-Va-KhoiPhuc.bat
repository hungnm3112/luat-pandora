@echo off
chcp 65001 >nul
title 1-Click Pull va Khoi Phuc Chat Antigravity (Luat Pandora)

tasklist /FI "IMAGENAME eq Antigravity.exe" 2>NUL | find /I "Antigravity.exe" >NUL
if "%ERRORLEVEL%"=="0" (
    echo [!] VUI LONG DONG HAN UNG DUNG ANTIGRAVITY TRUOC KHI CHAY FILE NAY
    echo     de tranh xung dot du lieu SQLite!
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

echo [*] Dang keo du lieu moi nhat va Submodule .agents tu GitHub ve may...
cd /d "%REPO_ROOT%"
git pull
if "%ERRORLEVEL%" NEQ "0" (
    echo [Loi] Git pull that bai!
    pause
    exit /b 1
)
git submodule update --init --recursive

echo.
echo [*] Dang khoi phuc va gop lich su chat Luat Pandora vao Antigravity...
python -u "%SYNC_DIR%sync_chat.py" unpack "%AG_DIR%" "%SYNC_DIR%Antigravity-Chat-Sync.zip"
if "%ERRORLEVEL%" NEQ "0" (
    echo [Loi] Khoi phuc du lieu hoi thoai that bai!
    pause
    exit /b 1
)

echo.
echo ======================================================================
echo [OK] KHOI PHUC 100%%! (Khong anh huong lich su chat cac du an khac)
echo      Hay mo Antigravity tai c:\Workspace\Project-luat-pandora\luat-pandora
echo      va chon lai cuoc hoi thoai trong History de trao doi tiep!
echo ======================================================================
pause

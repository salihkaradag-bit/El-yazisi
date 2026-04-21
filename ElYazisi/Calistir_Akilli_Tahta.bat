@echo off
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo HATA: .venv bulunamadi.
    echo Lutfen once sanal ortami olusturun.
    pause
    exit /b 1
)

echo Akilli Tahta baslatiliyor...
".venv\Scripts\python.exe" "akilli_tahta.py"

if errorlevel 1 (
    echo.
    echo Program bir hata ile kapandi.
    pause
)

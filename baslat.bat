@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONUTF8=1
where py >nul 2>nul
if %errorlevel%==0 (
  py main.py
) else (
  python main.py
)
if errorlevel 1 echo Python bulunamadi ya da program hata verdi. README.md dosyasindaki kurulum adimlarina bakin.
pause

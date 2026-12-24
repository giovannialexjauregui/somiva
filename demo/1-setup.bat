@echo off
rem Run this once, with the internet on.
cd /d "%~dp0"
py -3 -c "import sys; sys.exit(sys.version_info < (3, 11))" || (echo Python 3.11 or newer is needed. Get it from python.org, then run this again. & pause & exit /b 1)
py -3 -m venv .venv || (pause & exit /b 1)
.venv\Scripts\python -m pip install -r requirements.txt || (pause & exit /b 1)
.venv\Scripts\python build_vault.py || (pause & exit /b 1)
.venv\Scripts\python ask.py sleep
echo.
echo Copy this line into goose as the Command:
echo "%~dp0.venv\Scripts\python.exe" "%~dp0connector.py"
pause

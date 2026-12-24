@echo off
setlocal
rem Runs the AI model on your graphics card, then opens goose connected to it.
rem Everything stays on this computer. Only the first run downloads something: llama.cpp, 31 MB.
cd /d "%~dp0"
set "LL=%~dp0llama"
set "TAG=b13368"
set "SUM=77549767d85ad0fa04d8c5823394baad7b24ee032e2f444b065c65d51e125a07"
if exist "%LL%\llama-server.exe" goto model
echo Downloading llama.cpp %TAG% (31 MB)...
curl.exe -L --fail -o llama.zip "https://github.com/ggml-org/llama.cpp/releases/download/%TAG%/llama-%TAG%-bin-win-vulkan-x64.zip"
if errorlevel 1 goto bad
certutil -hashfile llama.zip SHA256 | findstr /i "%SUM%" >nul
if errorlevel 1 goto bad
mkdir "%LL%" 2>nul
tar.exe -xf llama.zip -C "%LL%"
if errorlevel 1 goto bad
del llama.zip
:model
set "MODEL="
for /r "%USERPROFILE%\.cache\huggingface\hub\models--unsloth--gemma-4-E4B-it-GGUF\snapshots" %%F in (*Q4_K_M.gguf) do set "MODEL=%%F"
if not defined MODEL (echo The AI model was not found. Download it in goose first. & pause & exit /b 1)
echo Loading the AI model on your graphics card...
start "Local AI model - keep this open" /min "%LL%\llama-server.exe" -m "%MODEL%" --alias gemma-4-local --host 127.0.0.1 --port 8091 -ngl 99 -c 16384 -np 1 --jinja --reasoning-budget 0 --temp 0.1 --offline
set /a N=0
:wait
curl.exe -s --fail http://127.0.0.1:8091/health >nul 2>&1
if not errorlevel 1 goto open
set /a N+=1
if %N% geq 90 (echo The model did not start. & pause & exit /b 1)
ping -n 2 127.0.0.1 >nul
goto wait
:open
set "GOOSE_PROVIDER=lmstudio"
set "GOOSE_MODEL=gemma-4-local"
set "LMSTUDIO_HOST=http://127.0.0.1:8091"
start "" "%LOCALAPPDATA%\Programs\Goose\Goose.exe"
echo Ready. goose is opening.
pause
exit /b 0
:bad
echo The download failed or did not match the expected file. Nothing was installed.
pause
exit /b 1

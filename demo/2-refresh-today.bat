@echo off
rem Run this on the day you record. It moves the made-up dates so they end this morning.
cd /d "%~dp0"
.venv\Scripts\python build_vault.py
.venv\Scripts\python ask.py sleep
pause

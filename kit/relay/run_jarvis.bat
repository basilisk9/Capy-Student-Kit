@echo off
cd /d "%~dp0"
python relay.py
if errorlevel 1 pause

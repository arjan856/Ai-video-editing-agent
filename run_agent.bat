@echo off
cd /d %~dp0
call .venv\Scripts\activate

REM Pass all arguments from the command line into Python
python video_agent.py %*

pause

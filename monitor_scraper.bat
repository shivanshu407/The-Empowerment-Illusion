@echo off
echo ========================================
echo SCRAPER PROGRESS MONITOR
echo ========================================
echo.

:loop
"C:\Users\SHIVANSHU\Desktop\VIBE Project\.venv\Scripts\python.exe" monitor_scraper_progress.py
echo Waiting 10 minutes for next check...
echo.
timeout /t 600 /nobreak >nul
goto loop

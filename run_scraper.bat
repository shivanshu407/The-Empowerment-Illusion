@echo off
echo ========================================
echo YOUTUBE COMMENT SCRAPER - LONG RUN
echo ========================================
echo.
echo This will run for 2-3 HOURS to collect all comments.
echo DO NOT CLOSE THIS WINDOW until you see "Scraping complete!"
echo.
echo Progress checkpoints will be saved every 5 minutes to:
echo   yt_scroll_all_comments.jsonl
echo.
echo Starting scraper...
echo.

"C:\Users\SHIVANSHU\Desktop\VIBE Project\.venv\Scripts\python.exe" youtube_scroll_simple.py

echo.
echo ========================================
echo SCRAPING FINISHED!
echo ========================================
echo.
echo Check the file: yt_scroll_all_comments.jsonl
echo.
pause

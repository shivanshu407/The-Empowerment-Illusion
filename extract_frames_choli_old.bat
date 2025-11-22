@echo off
echo ========================================
echo CHOLI KE PEECHE - FRAME EXTRACTION
echo ========================================
echo.
echo Extracting frames from: https://www.youtube.com/watch?v=3OXiqmUhB70
echo.
set VIDEO_URL=https://www.youtube.com/watch?v=3OXiqmUhB70

REM Create directory for old song frames
if not exist "analysis_frames_old" mkdir analysis_frames_old

echo Extracting frames at key timestamps for male gaze analysis...

REM Extract frames at specific timestamps showing male gaze elements
ffmpeg -ss 00:00:15 -i "%VIDEO_URL%" -frames:v 1 -q:v 2 "analysis_frames_old/choli_00_15_opening_gaze.jpg"

ffmpeg -ss 00:00:45 -i "%VIDEO_URL%" -frames:v 1 -q:v 2 "analysis_frames_old/choli_00_45_dance_focus.jpg"

ffmpeg -ss 00:01:20 -i "%VIDEO_URL%" -frames:v 1 -q:v 2 "analysis_frames_old/choli_01_20_costume_emphasis.jpg"

ffmpeg -ss 00:01:50 -i "%VIDEO_URL%" -frames:v 1 -q:v 2 "analysis_frames_old/choli_01_50_body_movement.jpg"

ffmpeg -ss 00:02:15 -i "%VIDEO_URL%" -frames:v 1 -q:v 2 "analysis_frames_old/choli_02_15_camera_angle.jpg"

ffmpeg -ss 00:02:45 -i "%VIDEO_URL%" -frames:v 1 -q:v 2 "analysis_frames_old/choli_02_45_crowd_reaction.jpg"

ffmpeg -ss 00:03:10 -i "%VIDEO_URL%" -frames:v 1 -q:v 2 "analysis_frames_old/choli_03_10_male_audience.jpg"

ffmpeg -ss 00:03:40 -i "%VIDEO_URL%" -frames:v 1 -q:v 2 "analysis_frames_old/choli_03_40_performance_end.jpg"

echo.
echo ========================================
echo Frame extraction complete!
echo ========================================
echo.
echo Frames saved to: analysis_frames_old/
echo.
echo Next step: Run comparative visual analysis
echo.
pause
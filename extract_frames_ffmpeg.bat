@echo off
echo.
echo ============================================================
echo  Advanced Frame Extraction using FFmpeg and yt-dlp
echo ============================================================
echo.

set YOUTUBE_URL="https://www.youtube.com/watch?v=huxhqphtDrM"
set OUTPUT_DIR="analysis_frames_ffmpeg"

REM Create the output directory if it doesn't exist
if not exist %OUTPUT_DIR% (
    echo Creating new directory for accurate frames: %OUTPUT_DIR%
    mkdir %OUTPUT_DIR%
) else (
    echo Clearing old frames from %OUTPUT_DIR%...
    del /Q %OUTPUT_DIR%\*.jpg
)

echo.
echo Step 1: Retrieving the best quality video stream URL...
REM Use yt-dlp to get the direct URL of the best MP4 stream
for /f "delims=" %%i in ('yt-dlp -f "bestvideo[ext=mp4]" --get-url %YOUTUBE_URL%') do set VIDEO_URL="%%i"

if not defined VIDEO_URL (
    echo.
    echo ERROR: Could not retrieve video stream URL.
    echo Please check your internet connection and the YouTube link.
    goto :eof
)

echo Video URL secured.
echo.
echo Step 2: Extracting frames with FFmpeg for maximum accuracy...
echo.

REM --- Timestamp Definitions ---
REM Format: ffmpeg -ss [timestamp] -i [video_url] -frames:v 1 [output_filename]

echo Extracting Objectification Frames...
ffmpeg -ss 00:00:28 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/Objectification_Submissive_Pose_028.jpg" -y
ffmpeg -ss 00:00:35 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/Objectification_Torso_Closeup_035.jpg" -y
ffmpeg -ss 00:00:51 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/Objectification_Legs_And_Back_051.jpg" -y
ffmpeg -ss 00:01:55 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/Objectification_Wet_Back_Closeup_155.jpg" -y
ffmpeg -ss 00:00:41 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/Objectification_Side_Profile_Focus_041.jpg" -y
ffmpeg -ss 00:01:01 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/Objectification_Low_Angle_Legs_101.jpg" -y

echo.
echo Extracting Empowerment Frames...
ffmpeg -ss 00:01:11 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/Empowerment_Commanding_Space_111.jpg" -y
ffmpeg -ss 00:02:15 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/Empowerment_Direct_Gaze_To_Camera_215.jpg" -y
ffmpeg -ss 00:00:31 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/Empowerment_Smiling_Self_Assured_031.jpg" -y
ffmpeg -ss 00:01:15 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/Empowerment_Leading_The_Dance_115.jpg" -y

echo.
echo Extracting Male Gaze Frames...
ffmpeg -ss 00:01:28 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/MaleGaze_SRK_POV_Shot_1_128.jpg" -y
ffmpeg -ss 00:01:48 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/MaleGaze_SRK_POV_Shot_2_148.jpg" -y
ffmpeg -ss 00:01:25 -i %VIDEO_URL% -frames:v 1 -q:v 2 "%OUTPUT_DIR%/MaleGaze_Observing_From_Afar_125.jpg" -y

echo.
echo ============================================================
echo  Extraction Complete!
echo  Check the '%OUTPUT_DIR%' folder for the new, accurate frames.
echo ============================================================
echo.

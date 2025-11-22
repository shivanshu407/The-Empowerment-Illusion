import cv2
import mediapipe as mp
import numpy as np
import pandas as pd
import os
from pathlib import Path

# Directories
TRAILERS_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/trailers"
CLIPS_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/film_clips"
DATA_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data"
OUTPUT_CSV = os.path.join(DATA_DIR, "film_analysis_metrics.csv")

# MediaPipe setup
mp_pose = mp.solutions.pose
mp_face = mp.solutions.face_detection

def analyze_video(video_path, max_frames=500):
    """
    Analyze a video file for body-to-face ratio and skin exposure.
    Returns: dict with metrics
    """
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print(f"  ✗ Failed to open: {video_path}")
        return None
    
    # Get video info
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    
    # Sample frames evenly
    frame_interval = max(1, total_frames // max_frames)
    
    face_areas = []
    body_areas = []
    skin_percentages = []
    
    with mp_pose.Pose(min_detection_confidence=0.5) as pose, \
         mp_face.FaceDetection(min_detection_confidence=0.5) as face_detection:
        
        frame_count = 0
        analyzed_count = 0
        
        while cap.isOpened() and analyzed_count < max_frames:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Only analyze every Nth frame
            if frame_count % frame_interval != 0:
                frame_count += 1
                continue
            
            frame_count += 1
            analyzed_count += 1
            
            # Convert to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            h, w, _ = frame.shape
            
            # Face detection
            face_results = face_detection.process(rgb_frame)
            if face_results.detections:
                for detection in face_results.detections:
                    bbox = detection.location_data.relative_bounding_box
                    face_w = bbox.width * w
                    face_h = bbox.height * h
                    face_areas.append(face_w * face_h)
            
            # Pose detection (body)
            pose_results = pose.process(rgb_frame)
            if pose_results.pose_landmarks:
                landmarks = pose_results.pose_landmarks.landmark
                
                # Calculate bounding box of visible body landmarks
                x_coords = [lm.x * w for lm in landmarks if lm.visibility > 0.5]
                y_coords = [lm.y * h for lm in landmarks if lm.visibility > 0.5]
                
                if x_coords and y_coords:
                    body_w = max(x_coords) - min(x_coords)
                    body_h = max(y_coords) - min(y_coords)
                    body_areas.append(body_w * body_h)
            
            # Skin exposure (simple heuristic: HSV color range for skin tones)
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            lower_skin = np.array([0, 20, 70], dtype=np.uint8)
            upper_skin = np.array([20, 255, 255], dtype=np.uint8)
            skin_mask = cv2.inRange(hsv, lower_skin, upper_skin)
            
            skin_pixels = np.sum(skin_mask > 0)
            total_pixels = h * w
            skin_pct = (skin_pixels / total_pixels) * 100
            skin_percentages.append(skin_pct)
    
    cap.release()
    
    # Calculate averages
    if not face_areas or not body_areas:
        print(f"  ⚠️  Insufficient detections")
        return None
    
    avg_face = np.mean(face_areas)
    avg_body = np.mean(body_areas)
    avg_skin = np.mean(skin_percentages)
    
    ratio = avg_body / avg_face if avg_face > 0 else 0
    
    return {
        'Avg_Face_Area': avg_face,
        'Avg_Body_Area': avg_body,
        'Body_Face_Ratio': ratio,
        'Skin_Exposure_Pct': avg_skin,
        'Frames_Analyzed': analyzed_count
    }

def process_all_videos():
    """Process all trailers and clips"""
    results = []
    
    # Get all video files
    video_files = []
    
    # Trailers
    if os.path.exists(TRAILERS_DIR):
        trailers = [(os.path.join(TRAILERS_DIR, f), f, 'Trailer') 
                    for f in os.listdir(TRAILERS_DIR) if f.endswith('.mp4')]
        video_files.extend(trailers)
    
    # Clips
    if os.path.exists(CLIPS_DIR):
        clips = [(os.path.join(CLIPS_DIR, f), f, 'Clip') 
                 for f in os.listdir(CLIPS_DIR) if f.endswith('.mp4')]
        video_files.extend(clips)
    
    print("=" * 70)
    print("VIBE 3.0: AI VISUAL ANALYSIS")
    print("=" * 70)
    print(f"Total videos to analyze: {len(video_files)}\n")
    
    for idx, (video_path, filename, source) in enumerate(video_files, 1):
        print(f"[{idx}/{len(video_files)}] {filename} ({source})")
        
        metrics = analyze_video(video_path)
        
        if metrics:
            metrics['Filename'] = filename
            metrics['Source'] = source
            results.append(metrics)
            print(f"  ✓ Body/Face Ratio: {metrics['Body_Face_Ratio']:.2f}")
            print(f"  ✓ Skin Exposure: {metrics['Skin_Exposure_Pct']:.1f}%")
        
        print()
    
    # Save results
    if results:
        df = pd.DataFrame(results)
        df.to_csv(OUTPUT_CSV, index=False)
        print("=" * 70)
        print("ANALYSIS COMPLETE")
        print("=" * 70)
        print(f"Videos analyzed: {len(results)}/{len(video_files)}")
        print(f"Success rate: {len(results)/len(video_files)*100:.1f}%")
        print(f"Output saved to: {OUTPUT_CSV}")
    else:
        print("No videos were successfully analyzed.")

if __name__ == "__main__":
    process_all_videos()

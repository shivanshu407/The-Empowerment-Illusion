import cv2
import mediapipe as mp
import numpy as np
import pandas as pd
import os
import glob

VIDEOS_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/videos"
OUTPUT_CSV = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/video_metrics.csv"

mp_pose = mp.solutions.pose
mp_face_detection = mp.solutions.face_detection

def detect_skin(frame):
    """
    Simple skin detection using HSV thresholding.
    Returns percentage of skin pixels.
    """
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # Define skin color range in HSV
    # These values are generic and might need tuning
    lower_skin = np.array([0, 20, 70], dtype=np.uint8)
    upper_skin = np.array([20, 255, 255], dtype=np.uint8)
    
    mask = cv2.inRange(hsv, lower_skin, upper_skin)
    skin_pixels = cv2.countNonZero(mask)
    total_pixels = frame.shape[0] * frame.shape[1]
    
    return (skin_pixels / total_pixels) * 100

def analyze_video(video_path):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error opening video: {video_path}")
        return None

    pose = mp_pose.Pose(static_image_mode=False, min_detection_confidence=0.5)
    face_detection = mp_face_detection.FaceDetection(min_detection_confidence=0.5)

    frame_count = 0
    total_body_area = 0
    total_face_area = 0
    total_skin_pct = 0
    analyzed_frames = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Process every 10th frame to speed up
        if frame_count % 10 != 0:
            frame_count += 1
            continue

        h, w, _ = frame.shape
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # 1. Face Detection
        face_area = 0
        face_results = face_detection.process(rgb_frame)
        if face_results.detections:
            for detection in face_results.detections:
                bbox = detection.location_data.relative_bounding_box
                # Calculate area (bbox is relative)
                area = (bbox.width * w) * (bbox.height * h)
                face_area += area

        # 2. Pose Detection (Body)
        body_area = 0
        pose_results = pose.process(rgb_frame)
        if pose_results.pose_landmarks:
            # Estimate body area using bounding box of landmarks
            landmarks = pose_results.pose_landmarks.landmark
            x_coords = [lm.x * w for lm in landmarks]
            y_coords = [lm.y * h for lm in landmarks]
            
            min_x, max_x = min(x_coords), max(x_coords)
            min_y, max_y = min(y_coords), max(y_coords)
            
            body_area = (max_x - min_x) * (max_y - min_y)

        # 3. Skin Detection
        skin_pct = detect_skin(frame)

        total_face_area += face_area
        total_body_area += body_area
        total_skin_pct += skin_pct
        analyzed_frames += 1
        frame_count += 1

    cap.release()
    pose.close()
    face_detection.close()

    if analyzed_frames == 0:
        return None

    avg_face_area = total_face_area / analyzed_frames
    avg_body_area = total_body_area / analyzed_frames
    avg_skin_pct = total_skin_pct / analyzed_frames
    
    # Avoid division by zero
    body_face_ratio = (avg_body_area / avg_face_area) if avg_face_area > 0 else 0

    return {
        'Avg_Face_Area': avg_face_area,
        'Avg_Body_Area': avg_body_area,
        'Body_Face_Ratio': body_face_ratio,
        'Skin_Exposure_Pct': avg_skin_pct,
        'Frames_Analyzed': analyzed_frames
    }

def batch_analyze():
    if not os.path.exists(VIDEOS_DIR):
        print(f"Directory not found: {VIDEOS_DIR}")
        return

    video_files = glob.glob(os.path.join(VIDEOS_DIR, "*.mp4")) + glob.glob(os.path.join(VIDEOS_DIR, "*.webm"))
    print(f"Found {len(video_files)} videos to analyze.")

    results = []
    
    # Load existing results if any
    if os.path.exists(OUTPUT_CSV):
        existing_df = pd.read_csv(OUTPUT_CSV)
        analyzed_files = existing_df['Filename'].tolist()
    else:
        analyzed_files = []

    for video_path in video_files:
        filename = os.path.basename(video_path)
        if filename in analyzed_files:
            print(f"Skipping {filename} (Already analyzed)")
            continue

        print(f"Analyzing: {filename}...")
        metrics = analyze_video(video_path)
        
        if metrics:
            metrics['Filename'] = filename
            results.append(metrics)
            print(f"  -> Ratio: {metrics['Body_Face_Ratio']:.2f}, Skin: {metrics['Skin_Exposure_Pct']:.1f}%")
            
            # Save incrementally
            df = pd.DataFrame([metrics])
            if not os.path.exists(OUTPUT_CSV):
                df.to_csv(OUTPUT_CSV, index=False)
            else:
                df.to_csv(OUTPUT_CSV, mode='a', header=False, index=False)
        else:
            print("  -> Failed to analyze.")

    print("Analysis complete.")

if __name__ == "__main__":
    batch_analyze()

import streamlit as st
from streamlit_image_comparison import image_comparison
import os

st.set_page_config(page_title="Visual Comparison", page_icon="👁️", layout="wide")

st.title("👁️ Visual Comparison: The Male Gaze")
st.markdown("Compare how objectification is framed in 1993 vs 2022.")

# Define frame pairs (assuming standard naming convention or placeholder)
# In a real scenario, we would map specific files. For now, I'll look for files in the directories.
OLD_FRAMES_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/analysis_frames_old"
NEW_FRAMES_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/analysis_frames"

# Helper to get list of images
def get_images(directory):
    if not os.path.exists(directory):
        return []
    return sorted([f for f in os.listdir(directory) if f.endswith(('.jpg', '.png', '.jpeg'))])

old_images = get_images(OLD_FRAMES_DIR)
new_images = get_images(NEW_FRAMES_DIR)

if not old_images or not new_images:
    st.error("Could not find image frames in the project directory.")
    st.info(f"Looking in: {OLD_FRAMES_DIR} and {NEW_FRAMES_DIR}")
else:
    # Slider to select frame index
    num_frames = min(len(old_images), len(new_images))
    frame_idx = st.slider("Select Frame Pair", 0, num_frames - 1, 0)
    
    col1, col2 = st.columns(2)
    
    img1_path = os.path.join(OLD_FRAMES_DIR, old_images[frame_idx])
    img2_path = os.path.join(NEW_FRAMES_DIR, new_images[frame_idx])
    
    st.subheader(f"Frame Comparison {frame_idx + 1}")
    
    # Using image comparison component
    # Note: This component might require images to be local or hosted. 
    # Streamlit usually handles local paths well if they are relative, but absolute paths can be tricky with some components.
    # We will try standard streamlit columns first as a fallback if the component has issues, 
    # but let's try the component.
    
    try:
        image_comparison(
            img1=img1_path,
            img2=img2_path,
            label1="1993 (Choli)",
            label2="2022 (Besharam)",
            width=700,
            starting_position=50,
            show_labels=True,
            make_responsive=True,
            in_memory=True
        )
    except Exception as e:
        st.warning(f"Could not load comparison slider: {e}")
        st.image([img1_path, img2_path], caption=["1993", "2022"], width=300)

    st.markdown("### Analysis")
    st.info(
        """
        **Observation:**
        Notice how the camera angle in 2022 often mimics the perspective of a voyeur (the "Male Gaze"), 
        whereas in 1993, the objectification was often more explicit in the lyrics and setting (visible male audience).
        """
    )

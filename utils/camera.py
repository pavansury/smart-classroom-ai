"""
Camera utilities for Smart Classroom AI
Handles camera initialization and configuration
"""

import cv2
import os
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.config import CAMERA_INDEX, CAMERA_WIDTH, CAMERA_HEIGHT, CAMERA_FPS

def start_camera(camera_index=None, width=None, height=None, fps=None):
    """
    Initialize and configure camera
    
    Args:
        camera_index: Camera device index (uses config default if None)
        width: Frame width (uses config default if None)
        height: Frame height (uses config default if None)
        fps: Frames per second (uses config default if None)
        
    Returns:
        cv2.VideoCapture object
    """
    # Use config defaults if not specified
    if camera_index is None:
        camera_index = CAMERA_INDEX
    if width is None:
        width = CAMERA_WIDTH
    if height is None:
        height = CAMERA_HEIGHT
    if fps is None:
        fps = CAMERA_FPS
    
    # Initialize camera
    cap = cv2.VideoCapture(camera_index)
    
    if not cap.isOpened():
        print(f"⚠️ Warning: Could not open camera {camera_index}")
        return cap
    
    # Set camera properties
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    cap.set(cv2.CAP_PROP_FPS, fps)
    
    # Verify settings
    actual_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    actual_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    actual_fps = int(cap.get(cv2.CAP_PROP_FPS))
    
    print(f"📷 Camera configured: {actual_width}x{actual_height} @ {actual_fps}fps")
    
    return cap

def release_camera(cap):
    """
    Release camera resources
    
    Args:
        cap: cv2.VideoCapture object
    """
    if cap and cap.isOpened():
        cap.release()
        print("📷 Camera released")
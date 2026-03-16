"""
Configuration settings for Smart Classroom AI System
"""

import os

# Mode Selection
# Set MODE to "testing" for 10-second updates (to see it work)
# Set MODE to "production" for 1-hour updates (for real use)
MODE = os.getenv("CLASSROOM_MODE", "testing")  # Change to "production" when deploying

# Camera Settings
CAMERA_INDEX = 0  # 0 for default camera, change for Raspberry Pi camera
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480
CAMERA_FPS = 30

# Model Settings
MODEL_PATH = "models/yolov8n.pt"
CONFIDENCE_THRESHOLD = 0.5
MODEL_DEVICE = "cpu"  # Use "cpu" for Raspberry Pi, "cuda" for GPU

# Detection Settings
TARGET_CLASS = "person"
MIN_DETECTION_SIZE = 50  # Minimum width/height in pixels

# Database Settings
DB_PATH = "database/attendance.db"
CSV_PATH = "data/attendance.csv"

# Dashboard Settings
DASHBOARD_PORT = 8501
DASHBOARD_REFRESH_INTERVAL = 2  # seconds

# Logging Settings - Mode Dependent
if MODE == "testing":
    SAVE_INTERVAL = 10  # Save every 10 seconds (TESTING MODE - see updates immediately)
    LIVE_THRESHOLD = 30  # Consider "live" if updated within 30 seconds
else:  # production
    SAVE_INTERVAL = 3600  # Save every 1 hour (PRODUCTION MODE - for real deployment)
    LIVE_THRESHOLD = 7200  # Consider "live" if updated within 2 hours

LOG_DETECTIONS = True

# Display Settings
DISPLAY_BOUNDING_BOXES = True
DISPLAY_CONFIDENCE = True
DISPLAY_COUNT = True
BOX_COLOR = (0, 255, 0)  # Green
TEXT_COLOR = (0, 255, 0)  # Green
FONT_SCALE = 1
FONT_THICKNESS = 2

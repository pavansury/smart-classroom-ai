"""
Download YOLOv8 model for Smart Classroom AI
"""

from ultralytics import YOLO
import os

print("📥 Downloading YOLOv8 nano model...")
print("This may take a few minutes depending on your internet connection.")
print()

try:
    # This will automatically download the model if it doesn't exist
    model = YOLO('yolov8n.pt')
    print("✅ Model downloaded successfully!")
    
    # Move to models directory
    import shutil
    source = 'yolov8n.pt'
    destination = 'models/yolov8n.pt'
    
    if os.path.exists(source):
        shutil.move(source, destination)
        print(f"✅ Model moved to {destination}")
    
    print()
    print("Model details:")
    print(f"  - Model: YOLOv8 Nano")
    print(f"  - Location: {destination}")
    print(f"  - Size: ~6 MB")
    print()
    print("✅ Ready to run! Execute:")
    print("   /home/pavan/Desktop/smart-classroom-ai/venv/bin/python -m app.main")
    
except Exception as e:
    print(f"❌ Error downloading model: {e}")
    print()
    print("Please check your internet connection and try again.")

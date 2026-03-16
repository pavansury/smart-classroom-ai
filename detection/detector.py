"""
People detection module using YOLOv8
Detects people in video frames using pretrained YOLO model
"""

from ultralytics import YOLO
import os
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.config import MODEL_PATH, CONFIDENCE_THRESHOLD, MODEL_DEVICE, TARGET_CLASS

# Initialize model
model = None

def load_model():
    """Load YOLOv8 model"""
    global model
    
    if model is None:
        try:
            model = YOLO(MODEL_PATH)
            print(f"✅ Model loaded: {MODEL_PATH}")
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            # Fallback to default model name
            try:
                model = YOLO("yolov8n.pt")
                print("✅ Loaded fallback model: yolov8n.pt")
            except:
                raise Exception("Failed to load YOLO model")
    
    return model

def detect_people(frame, confidence=None):
    """
    Detect people in a frame
    
    Args:
        frame: Video frame to process
        confidence: Optional confidence threshold (uses config default if None)
        
    Returns:
        List of bounding boxes [x1, y1, x2, y2] for detected people
    """
    global model
    
    if model is None:
        model = load_model()
    
    if confidence is None:
        confidence = CONFIDENCE_THRESHOLD
    
    try:
        # Run detection
        if model is not None:
            results = model(frame, conf=confidence, device=MODEL_DEVICE, verbose=False)
            
            people = []
            
            for r in results:
                for box in r.boxes:
                    cls = int(box.cls)
                    conf = float(box.conf)
                    
                    # Check if detected object is a person
                    if model.names[cls] == TARGET_CLASS and conf >= confidence:
                        x1, y1, x2, y2 = box.xyxy[0]
                        people.append([int(x1), int(y1), int(x2), int(y2)])
            
            return people
        else:
            return []
        
    except Exception as e:
        print(f"⚠️ Detection error: {e}")
        return []

# Preload model on import
load_model()
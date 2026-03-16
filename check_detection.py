"""
Diagnostic script to check detection accuracy
"""

import cv2
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from detection.detector import detect_people
from app.config import CAMERA_INDEX, CONFIDENCE_THRESHOLD

def test_detection():
    """Test camera and detection accuracy"""
    
    print("=" * 70)
    print("  🔍 Detection Accuracy Test")
    print("=" * 70)
    
    # Try to open camera
    cap = cv2.VideoCapture(CAMERA_INDEX)
    
    if not cap.isOpened():
        print("❌ Camera not available")
        cap.release()
        return
    
    print(f"✅ Camera opened (Index: {CAMERA_INDEX})")
    print(f"📊 Confidence Threshold: {CONFIDENCE_THRESHOLD}")
    print("\n📸 Testing detection on 10 frames...")
    print("-" * 70)
    
    counts = []
    
    for i in range(10):
        ret, frame = cap.read()
        
        if not ret:
            print(f"❌ Frame {i+1}: Failed to read")
            continue
        
        # Detect people
        detections = detect_people(frame, confidence=CONFIDENCE_THRESHOLD)
        count = len(detections)
        counts.append(count)
        
        print(f"📸 Frame {i+1}: {count} people detected")
    
    cap.release()
    
    if counts:
        avg_count = sum(counts) / len(counts)
        max_count = max(counts)
        min_count = min(counts)
        
        print("-" * 70)
        print(f"\n📊 Detection Summary:")
        print(f"   Average: {avg_count:.1f} students")
        print(f"   Maximum: {max_count} students")
        print(f"   Minimum: {min_count} students")
        print(f"   Variation: {max_count - min_count} students")
        
        if max_count - min_count > 5:
            print("\n⚠️  WARNING: High variation detected!")
            print("   This suggests inconsistent detection. Possible causes:")
            print("   - Low confidence threshold")
            print("   - Poor lighting conditions")
            print("   - Camera movement")
            print("   - False positives in background")
        
        if avg_count > 5:
            print("\n⚠️  WARNING: High detection count!")
            print("   Are you sure there are this many people in view?")
            print("   You may be detecting objects in the background.")
            print(f"   Current confidence threshold: {CONFIDENCE_THRESHOLD}")
            print("   Recommendation: Increase to 0.6 or 0.7")
    
    print("\n" + "=" * 70)
    print("✅ Test Complete")
    print("=" * 70)

if __name__ == "__main__":
    test_detection()

#!/usr/bin/env python3
"""
Simple test version that works with just OpenCV
This will test your camera and basic functionality
"""

import cv2
import numpy as np

def simple_camera_test():
    """Simple camera test without pose detection"""
    print("🎥 Simple Camera Test")
    print("📹 Testing your webcam...")
    print("⌨️  Press 'q' to quit")
    print("-" * 40)
    
    # Initialize camera
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Could not open camera")
        return
    
    print("✅ Camera opened successfully!")
    print("🎯 You should see a window with your camera feed")
    
    counter = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Error: Could not read from camera")
            break
        
        # Add some basic UI
        cv2.putText(frame, "Camera Test - Press 'q' to quit", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, f"Frame Count: {counter}", (10, 70), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        # Show the frame
        cv2.imshow('Camera Test', frame)
        
        counter += 1
        
        # Break on 'q' key
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print(f"✅ Camera test completed! Processed {counter} frames")

if __name__ == "__main__":
    try:
        simple_camera_test()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure OpenCV is installed: pip install opencv-python")

#!/usr/bin/env python3
"""
Simple Push-up Counter without MediaPipe
Uses basic OpenCV for testing
"""

import cv2
import numpy as np

def simple_pushup_counter():
    """Simple push-up counter using basic OpenCV"""
    print("🏋️ Simple Push-up Counter")
    print("📹 Position yourself in front of the camera")
    print("⌨️  Press 'q' to quit")
    print("🎯 This is a basic test - no pose detection yet")
    print("-" * 50)
    
    # Initialize camera
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Could not open camera")
        return
    
    print("✅ Camera opened successfully!")
    
    counter = 0
    frame_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Error: Could not read from camera")
            break
        
        frame_count += 1
        
        # Add UI elements
        cv2.putText(frame, "Simple Push-up Counter", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, f"REPS: {counter}", (10, 70), 
                   cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)
        cv2.putText(frame, "Press 'q' to quit", (10, 110), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, "Press 'r' to reset counter", (10, 140), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, "Press 'c' to count +1", (10, 170), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Add a rectangle for visual reference
        cv2.rectangle(frame, (50, 200), (590, 400), (0, 255, 255), 2)
        cv2.putText(frame, "Position yourself here", (60, 220), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        
        # Show the frame
        cv2.imshow('Simple Push-up Counter', frame)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('r'):
            counter = 0
            print("🔄 Counter reset!")
        elif key == ord('c'):
            counter += 1
            print(f"💪 Push-up count: {counter}")
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print(f"✅ Session completed! Total push-ups: {counter}")
    print(f"📊 Frames processed: {frame_count}")

if __name__ == "__main__":
    try:
        simple_pushup_counter()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure OpenCV is installed: pip install opencv-python")

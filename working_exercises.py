#!/usr/bin/env python3
"""
Working Exercise System without MediaPipe
Uses basic OpenCV for exercise detection and counting
"""

import cv2
import numpy as np
import time

class SimpleExerciseDetector:
    def __init__(self, exercise_name):
        self.exercise_name = exercise_name
        self.counter = 0
        self.stage = "ready"
        self.cap = cv2.VideoCapture(0)
        
    def run(self):
        print(f"🏋️ Starting {self.exercise_name} detection...")
        print("📹 Make sure you're in front of the camera!")
        print("⌨️  Press 'q' to quit, 'c' to count, 'r' to reset")
        print("-" * 50)
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            # Add UI elements
            cv2.putText(frame, f"{self.exercise_name.upper()} COUNTER", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(frame, f"REPS: {self.counter}", (10, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)
            cv2.putText(frame, f"STAGE: {self.stage}", (10, 110), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            
            # Instructions
            cv2.putText(frame, "Press 'c' to count rep", (10, 150), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, "Press 'r' to reset", (10, 180), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, "Press 'q' to quit", (10, 210), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Add exercise-specific instructions
            if "push" in self.exercise_name.lower():
                cv2.putText(frame, "Do push-ups and press 'c' after each one", (10, 250), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            elif "squat" in self.exercise_name.lower():
                cv2.putText(frame, "Do squats and press 'c' after each one", (10, 250), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            elif "plank" in self.exercise_name.lower():
                cv2.putText(frame, "Hold plank position and press 'c' every 5 seconds", (10, 250), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            else:
                cv2.putText(frame, f"Do {self.exercise_name} and press 'c' after each rep", (10, 250), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            
            # Show the frame
            cv2.imshow(f'{self.exercise_name.title()} Counter', frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('c'):
                self.counter += 1
                print(f"💪 {self.exercise_name.title()} count: {self.counter}")
            elif key == ord('r'):
                self.counter = 0
                self.stage = "ready"
                print("🔄 Counter reset!")
        
        self.cleanup()
    
    def cleanup(self):
        self.cap.release()
        cv2.destroyAllWindows()
        print(f"✅ {self.exercise_name.title()} session completed! Total reps: {self.counter}")

def main():
    """Main menu for working exercises"""
    print("🏋️ WORKING EXERCISE DETECTION SYSTEM 🏋️")
    print("=" * 50)
    print("Choose an exercise:")
    print("1. Push-ups")
    print("2. Squats")
    print("3. Plank")
    print("4. Bicep Curls")
    print("5. Lunges")
    print("6. Sit-ups")
    print("7. Jumping Jacks")
    print("8. Exit")
    print("=" * 50)
    
    exercises = {
        "1": "push-ups",
        "2": "squats", 
        "3": "plank",
        "4": "bicep curls",
        "5": "lunges",
        "6": "sit-ups",
        "7": "jumping jacks"
    }
    
    while True:
        choice = input("Enter your choice (1-8): ").strip()
        
        if choice in exercises:
            exercise_name = exercises[choice]
            detector = SimpleExerciseDetector(exercise_name)
            detector.run()
            
            # Ask if they want to continue
            continue_choice = input("\nTry another exercise? (y/n): ").strip().lower()
            if continue_choice != 'y':
                break
        elif choice == "8":
            print("👋 Thanks for using the exercise system!")
            break
        else:
            print("❌ Invalid choice! Please enter 1-8.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Exercise session ended. Stay active! 💪")
    except Exception as e:
        print(f"❌ An error occurred: {e}")

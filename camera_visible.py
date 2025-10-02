#!/usr/bin/env python3
"""
Camera Visible Exercise System - Shows camera feed clearly with minimal UI
"""

import cv2
import numpy as np
import time
import sys

class CameraVisibleDetector:
    def __init__(self, exercise_name):
        self.exercise_name = exercise_name
        self.counter = 0
        self.stage = "ready"
        self.cap = cv2.VideoCapture(0)
        self.start_time = time.time()
        
        # Set camera resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    def draw_minimal_ui(self, frame):
        """Draw minimal UI that doesn't cover the camera"""
        height, width = frame.shape[:2]
        
        # Only draw small overlay elements
        
        # Small counter in top-left corner
        counter_text = f"REPS: {self.counter}"
        cv2.rectangle(frame, (10, 10), (150, 40), (0, 0, 0), -1)
        cv2.rectangle(frame, (10, 10), (150, 40), (0, 255, 0), 2)
        cv2.putText(frame, counter_text, (15, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Small exercise name in top-right corner
        exercise_text = self.exercise_name.upper()
        text_size = cv2.getTextSize(exercise_text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0]
        cv2.rectangle(frame, (width - text_size[0] - 20, 10), (width - 10, 40), (0, 0, 0), -1)
        cv2.rectangle(frame, (width - text_size[0] - 20, 10), (width - 10, 40), (255, 165, 0), 2)
        cv2.putText(frame, exercise_text, (width - text_size[0] - 15, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 165, 0), 2)
        
        # Small instructions at bottom
        instructions = "C=Count  R=Reset  Q=Quit"
        inst_size = cv2.getTextSize(instructions, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)[0]
        cv2.rectangle(frame, (width//2 - inst_size[0]//2 - 10, height - 30), 
                     (width//2 + inst_size[0]//2 + 10, height - 10), (0, 0, 0), -1)
        cv2.rectangle(frame, (width//2 - inst_size[0]//2 - 10, height - 30), 
                     (width//2 + inst_size[0]//2 + 10, height - 10), (255, 255, 0), 1)
        cv2.putText(frame, instructions, (width//2 - inst_size[0]//2 - 5, height - 15), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
        
        # Small progress indicator at bottom-left
        progress_text = f"{self.counter}/20"
        cv2.putText(frame, progress_text, (10, height - 15), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Small timer at bottom-right
        session_time = int(time.time() - self.start_time)
        time_text = f"{session_time}s"
        time_size = cv2.getTextSize(time_text, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)[0]
        cv2.putText(frame, time_text, (width - time_size[0] - 10, height - 15), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    def run(self):
        print(f"📹 Starting {self.exercise_name.title()} - Camera should be clearly visible!")
        print("🎯 You should see yourself in the camera with small UI overlays")
        print("⌨️  Press 'c' to count, 'r' to reset, 'q' to quit")
        print("-" * 60)
        
        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    print("❌ Error: Could not read from camera")
                    break
                
                # Flip frame horizontally for mirror effect
                frame = cv2.flip(frame, 1)
                
                # Draw minimal UI
                self.draw_minimal_ui(frame)
                
                # Show the frame
                cv2.imshow(f'{self.exercise_name.title()} - Camera Visible', frame)
                
                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print("👋 Quitting...")
                    break
                elif key == ord('c'):
                    self.counter += 1
                    print(f"💪 {self.exercise_name.title()} count: {self.counter}")
                elif key == ord('r'):
                    self.counter = 0
                    self.start_time = time.time()
                    print("🔄 Counter reset!")
                
        except KeyboardInterrupt:
            print("\n👋 Interrupted by user")
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Proper cleanup"""
        try:
            if self.cap.isOpened():
                self.cap.release()
            cv2.destroyAllWindows()
            time.sleep(0.1)
            print(f"✅ Session completed! Total reps: {self.counter}")
        except:
            pass

def main():
    """Simple menu"""
    print("\n" + "="*40)
    print("📹 CAMERA VISIBLE EXERCISE SYSTEM")
    print("="*40)
    print("Choose exercise:")
    print("1. Push-ups")
    print("2. Squats") 
    print("3. Plank")
    print("4. Bicep Curls")
    print("5. Lunges")
    print("6. Sit-ups")
    print("7. Jumping Jacks")
    print("8. Exit")
    print("="*40)
    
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
        try:
            choice = input("\nEnter choice (1-8): ").strip()
            
            if choice == "8":
                print("👋 Thanks!")
                break
            elif choice in exercises:
                exercise_name = exercises[choice]
                detector = CameraVisibleDetector(exercise_name)
                detector.run()
                
                continue_choice = input("\nAnother exercise? (y/n): ").strip().lower()
                if continue_choice != 'y':
                    break
            else:
                print("❌ Invalid choice!")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Session ended!")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        cv2.destroyAllWindows()
        sys.exit(0)

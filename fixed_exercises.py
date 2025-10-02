#!/usr/bin/env python3
"""
Fixed Exercise Detection System - Clean UI, Proper Camera, Smooth Quit
"""

import cv2
import numpy as np
import time
import sys

class FixedExerciseDetector:
    def __init__(self, exercise_name):
        self.exercise_name = exercise_name
        self.counter = 0
        self.stage = "ready"
        self.cap = cv2.VideoCapture(0)
        self.start_time = time.time()
        
        # Set reasonable camera resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        # Colors
        self.colors = {
            'primary': (0, 255, 0),      # Green
            'secondary': (255, 165, 0),  # Orange
            'accent': (255, 255, 0),     # Yellow
            'text': (255, 255, 255),     # White
            'background': (0, 0, 0),     # Black
        }
    
    def draw_clean_ui(self, frame):
        """Draw clean UI that doesn't cover the camera"""
        height, width = frame.shape[:2]
        
        # Top banner - thin and clean
        cv2.rectangle(frame, (0, 0), (width, 60), (0, 0, 0), -1)
        cv2.rectangle(frame, (0, 60), (width, 62), self.colors['primary'], 2)
        
        # Exercise title
        title = self.exercise_name.upper().replace("-", " ")
        cv2.putText(frame, title, (10, 35), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, self.colors['primary'], 2)
        
        # Counter in top right
        counter_text = f"REPS: {self.counter}"
        text_size = cv2.getTextSize(counter_text, cv2.FONT_HERSHEY_SIMPLEX, 1, 2)[0]
        cv2.putText(frame, counter_text, (width - text_size[0] - 10, 35), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, self.colors['accent'], 2)
        
        # Bottom info bar - thin and clean
        cv2.rectangle(frame, (0, height-80), (width, height), (0, 0, 0), -1)
        cv2.rectangle(frame, (0, height-80), (width, height-78), self.colors['primary'], 2)
        
        # Instructions at bottom
        instructions = [
            "C = Count Rep",
            "R = Reset", 
            "Q = Quit"
        ]
        
        y_pos = height - 50
        x_pos = 10
        for instruction in instructions:
            cv2.putText(frame, instruction, (x_pos, y_pos), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.colors['text'], 2)
            x_pos += 120
        
        # Session time
        session_time = int(time.time() - self.start_time)
        time_text = f"Time: {session_time}s"
        time_size = cv2.getTextSize(time_text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0]
        cv2.putText(frame, time_text, (width - time_size[0] - 10, height - 50), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.colors['text'], 2)
        
        # Progress bar at bottom
        progress = min(self.counter / 20, 1.0)
        bar_width = int((width - 20) * progress)
        if bar_width > 0:
            cv2.rectangle(frame, (10, height-20), (10 + bar_width, height-10), self.colors['primary'], -1)
        
        # Progress text
        progress_text = f"Goal: 20 reps ({self.counter}/20)"
        cv2.putText(frame, progress_text, (10, height-25), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, self.colors['text'], 1)
    
    def run(self):
        print(f"🏋️ Starting {self.exercise_name.title()} Counter...")
        print("📹 You should see yourself clearly in the camera!")
        print("⌨️  Press 'c' to count, 'r' to reset, 'q' to quit")
        print("-" * 50)
        
        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    print("❌ Error: Could not read from camera")
                    break
                
                # Flip frame horizontally for mirror effect
                frame = cv2.flip(frame, 1)
                
                # Draw clean UI
                self.draw_clean_ui(frame)
                
                # Show the frame
                cv2.imshow(f'{self.exercise_name.title()} Counter', frame)
                
                # Handle key presses with proper exit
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
        """Proper cleanup to avoid hanging"""
        try:
            if self.cap.isOpened():
                self.cap.release()
            cv2.destroyAllWindows()
            # Give it a moment to close properly
            time.sleep(0.1)
            print(f"✅ {self.exercise_name.title()} session completed!")
            print(f"🏆 Total reps: {self.counter}")
        except:
            pass

def main():
    """Simple, clean main menu"""
    print("\n" + "="*50)
    print("🏋️ EXERCISE DETECTION SYSTEM")
    print("="*50)
    print("Choose your exercise:")
    print("1. Push-ups")
    print("2. Squats")
    print("3. Plank")
    print("4. Bicep Curls")
    print("5. Lunges")
    print("6. Sit-ups")
    print("7. Jumping Jacks")
    print("8. Exit")
    print("="*50)
    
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
            choice = input("\nEnter your choice (1-8): ").strip()
            
            if choice == "8":
                print("👋 Thanks for using the Exercise System!")
                break
            elif choice in exercises:
                exercise_name = exercises[choice]
                detector = FixedExerciseDetector(exercise_name)
                detector.run()
                
                # Ask if they want to continue
                continue_choice = input("\nTry another exercise? (y/n): ").strip().lower()
                if continue_choice != 'y':
                    print("👋 Great workout! Stay healthy! 💪")
                    break
            else:
                print("❌ Invalid choice! Please enter 1-8.")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Exercise session ended. Stay active! 💪")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
    finally:
        # Ensure everything is cleaned up
        cv2.destroyAllWindows()
        sys.exit(0)

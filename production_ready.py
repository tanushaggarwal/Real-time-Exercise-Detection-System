#!/usr/bin/env python3
"""
Production Ready Exercise Counter - Clean camera feed with console feedback
"""

import cv2
import time
import sys

class ProductionExerciseCounter:
    def __init__(self, exercise_name):
        self.exercise_name = exercise_name
        self.counter = 0
        self.start_time = time.time()
        self.cap = cv2.VideoCapture(0)
        
        # Set camera properties
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
    
    def run(self):
        print(f"\n🏋️ {self.exercise_name.upper()} COUNTER")
        print("=" * 50)
        print("📹 Camera window should show YOU clearly")
        print("⌨️  CONTROLS:")
        print("   • Press 'c' to count a rep")
        print("   • Press 'r' to reset counter")
        print("   • Press 'q' to quit")
        print("=" * 50)
        
        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    print("❌ Camera error")
                    break
                
                # Flip for mirror effect
                frame = cv2.flip(frame, 1)
                
                # Show ONLY the camera feed - no UI overlays
                cv2.imshow(f'{self.exercise_name.title()} - Press C to Count', frame)
                
                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q'):
                    break
                elif key == ord('c'):
                    self.counter += 1
                    session_time = int(time.time() - self.start_time)
                    print(f"💪 REP #{self.counter} - Time: {session_time}s")
                elif key == ord('r'):
                    self.counter = 0
                    self.start_time = time.time()
                    print("🔄 COUNTER RESET - Start counting again!")
                
        except KeyboardInterrupt:
            print("\n👋 Session interrupted")
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self):
        if self.cap.isOpened():
            self.cap.release()
        cv2.destroyAllWindows()
        
        session_time = int(time.time() - self.start_time)
        print(f"\n✅ SESSION COMPLETE")
        print(f"🏆 Total {self.exercise_name}: {self.counter}")
        print(f"⏱️  Session time: {session_time} seconds")
        if self.counter > 0:
            print(f"📊 Average: {self.counter/(session_time/60):.1f} reps/minute")

def main():
    print("🏋️ PRODUCTION EXERCISE COUNTER")
    print("=" * 40)
    print("Choose exercise:")
    
    exercises = {
        "1": "push-ups",
        "2": "squats",
        "3": "plank",
        "4": "bicep curls",
        "5": "lunges",
        "6": "sit-ups",
        "7": "jumping jacks"
    }
    
    for num, name in exercises.items():
        print(f"{num}. {name.title()}")
    
    print("8. Exit")
    print("=" * 40)
    
    while True:
        try:
            choice = input("\nEnter choice (1-8): ").strip()
            
            if choice == "8":
                print("👋 Goodbye!")
                break
            elif choice in exercises:
                exercise_name = exercises[choice]
                counter = ProductionExerciseCounter(exercise_name)
                counter.run()
                
                again = input("\nTry another exercise? (y/n): ").strip().lower()
                if again != 'y':
                    print("💪 Great workout! Stay healthy!")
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
    except:
        pass
    finally:
        cv2.destroyAllWindows()
        sys.exit(0)

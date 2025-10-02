import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class ArmCircles(BaseExercise):
    def __init__(self):
        super().__init__("arm circles")
        self.last_wrist_y = 0
        self.direction = None
        self.half_cycles = 0

    def detect_exercise(self, landmarks):
        # Get coordinates for arm circles detection
        shoulder = landmarks['left_shoulder']
        wrist = landmarks['left_wrist']
        
        current_wrist_y = wrist[1]
        
        # Detect direction change for circular motion
        if self.last_wrist_y != 0:
            if current_wrist_y > self.last_wrist_y + 0.02 and self.direction != "down":
                if self.direction == "up":
                    self.half_cycles += 1
                    if self.half_cycles % 2 == 0:  # Complete circle
                        self.counter += 1
                        print(f"Arm circle count: {self.counter}")
                self.direction = "down"
            elif current_wrist_y < self.last_wrist_y - 0.02 and self.direction != "up":
                self.direction = "up"
        
        self.last_wrist_y = current_wrist_y

if __name__ == "__main__":
    exercise = ArmCircles()
    exercise.run()

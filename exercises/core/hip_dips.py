import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class HipDips(BaseExercise):
    def __init__(self):
        super().__init__("hip dips")
        self.last_hip_y = 0
        self.direction = None

    def detect_exercise(self, landmarks):
        # Get coordinates
        hip = landmarks['left_hip']
        
        current_hip_y = hip[1]
        
        # Detect hip dip motion (lateral hip movement)
        if self.last_hip_y != 0:
            if current_hip_y > self.last_hip_y + 0.02 and self.direction != "down":
                if self.direction == "up":
                    self.counter += 1
                    print(f"Hip dip count: {self.counter}")
                self.direction = "down"
                self.stage = "down"
            elif current_hip_y < self.last_hip_y - 0.02 and self.direction != "up":
                self.direction = "up"
                self.stage = "up"
        
        self.last_hip_y = current_hip_y

if __name__ == "__main__":
    exercise = HipDips()
    exercise.run()

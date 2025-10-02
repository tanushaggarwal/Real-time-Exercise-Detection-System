import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class CrabWalks(BaseExercise):
    def __init__(self):
        super().__init__("crab walks")
        self.last_hip_y = 0
        self.direction = None

    def detect_exercise(self, landmarks):
        # Get coordinates
        hip = landmarks['left_hip']
        shoulder = landmarks['left_shoulder']
        
        current_hip_y = hip[1]
        shoulder_y = shoulder[1]
        
        # Detect crab walk motion (hip moving up and down in crab position)
        if self.last_hip_y != 0:
            if current_hip_y > self.last_hip_y + 0.02 and self.direction != "up":
                if self.direction == "down":
                    self.counter += 1
                    print(f"Crab walk step count: {self.counter}")
                self.direction = "up"
                self.stage = "up"
            elif current_hip_y < self.last_hip_y - 0.02 and self.direction != "down":
                self.direction = "down"
                self.stage = "down"
        
        self.last_hip_y = current_hip_y

if __name__ == "__main__":
    exercise = CrabWalks()
    exercise.run()

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class SideSteps(BaseExercise):
    def __init__(self):
        super().__init__("side steps")
        self.last_hip_x = 0
        self.direction = None

    def detect_exercise(self, landmarks):
        # Get coordinates
        hip = landmarks['left_hip']
        
        current_hip_x = hip[0]
        
        # Detect side step motion
        if self.last_hip_x != 0:
            if current_hip_x > self.last_hip_x + 0.02 and self.direction != "right":
                if self.direction == "left":
                    self.counter += 1
                    print(f"Side step count: {self.counter}")
                self.direction = "right"
                self.stage = "right"
            elif current_hip_x < self.last_hip_x - 0.02 and self.direction != "left":
                self.direction = "left"
                self.stage = "left"
        
        self.last_hip_x = current_hip_x

if __name__ == "__main__":
    exercise = SideSteps()
    exercise.run()

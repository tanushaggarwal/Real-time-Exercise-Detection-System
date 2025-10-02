import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class ButtKicks(BaseExercise):
    def __init__(self):
        super().__init__("butt kicks")
        self.last_heel_y = 0
        self.direction = None

    def detect_exercise(self, landmarks):
        # Get coordinates
        heel = landmarks['left_heel']
        hip = landmarks['left_hip']
        
        current_heel_y = heel[1]
        hip_y = hip[1]
        
        # Detect butt kick motion (heel going toward glutes)
        if self.last_heel_y != 0:
            if current_heel_y > hip_y - 0.02 and self.direction != "up":
                if self.direction == "down":
                    self.counter += 1
                    print(f"Butt kick count: {self.counter}")
                self.direction = "up"
                self.stage = "kick"
            elif current_heel_y < hip_y + 0.05 and self.direction != "down":
                self.direction = "down"
                self.stage = "down"
        
        self.last_heel_y = current_heel_y

if __name__ == "__main__":
    exercise = ButtKicks()
    exercise.run()

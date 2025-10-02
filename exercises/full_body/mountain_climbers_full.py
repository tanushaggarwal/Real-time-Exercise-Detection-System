import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class MountainClimbersFull(BaseExercise):
    def __init__(self):
        super().__init__("mountain climbers")
        self.last_knee_y = 0
        self.direction = None

    def detect_exercise(self, landmarks):
        # Get coordinates
        knee = landmarks['left_knee']
        hip = landmarks['left_hip']
        
        current_knee_y = knee[1]
        hip_y = hip[1]
        
        # Detect mountain climber motion (knee to chest)
        if self.last_knee_y != 0:
            if current_knee_y < hip_y - 0.05 and self.direction != "up":
                if self.direction == "down":
                    self.counter += 1
                    print(f"Mountain climber count: {self.counter}")
                self.direction = "up"
                self.stage = "knee up"
            elif current_knee_y > hip_y + 0.02 and self.direction != "down":
                self.direction = "down"
                self.stage = "knee down"
        
        self.last_knee_y = current_knee_y

if __name__ == "__main__":
    exercise = MountainClimbersFull()
    exercise.run()

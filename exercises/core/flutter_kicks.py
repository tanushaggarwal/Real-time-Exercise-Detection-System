import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class FlutterKicks(BaseExercise):
    def __init__(self):
        super().__init__("flutter kicks")
        self.last_ankle_y = 0
        self.direction = None

    def detect_exercise(self, landmarks):
        # Get coordinates
        ankle = landmarks['left_ankle']
        hip = landmarks['left_hip']
        
        current_ankle_y = ankle[1]
        hip_y = hip[1]
        
        # Detect flutter kick motion (alternating leg kicks)
        if self.last_ankle_y != 0:
            if current_ankle_y < hip_y - 0.05 and self.direction != "up":
                if self.direction == "down":
                    self.counter += 1
                    print(f"Flutter kick count: {self.counter}")
                self.direction = "up"
                self.stage = "kick up"
            elif current_ankle_y > hip_y + 0.02 and self.direction != "down":
                self.direction = "down"
                self.stage = "kick down"
        
        self.last_ankle_y = current_ankle_y

if __name__ == "__main__":
    exercise = FlutterKicks()
    exercise.run()

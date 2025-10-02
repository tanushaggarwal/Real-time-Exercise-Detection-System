import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class BirdDog(BaseExercise):
    def __init__(self):
        super().__init__("bird dog")
        self.last_shoulder_y = 0
        self.direction = None

    def detect_exercise(self, landmarks):
        # Get coordinates
        shoulder = landmarks['left_shoulder']
        hip = landmarks['left_hip']
        
        current_shoulder_y = shoulder[1]
        hip_y = hip[1]
        
        # Detect bird dog motion (opposite arm and leg extension)
        if self.last_shoulder_y != 0:
            if current_shoulder_y < hip_y - 0.05 and self.direction != "up":
                if self.direction == "down":
                    self.counter += 1
                    print(f"Bird dog count: {self.counter}")
                self.direction = "up"
                self.stage = "extend"
            elif current_shoulder_y > hip_y + 0.02 and self.direction != "down":
                self.direction = "down"
                self.stage = "neutral"
        
        self.last_shoulder_y = current_shoulder_y

if __name__ == "__main__":
    exercise = BirdDog()
    exercise.run()

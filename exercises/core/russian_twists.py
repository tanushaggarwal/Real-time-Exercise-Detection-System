import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class RussianTwists(BaseExercise):
    def __init__(self):
        super().__init__("russian twists")
        self.last_shoulder_x = 0
        self.direction = None

    def detect_exercise(self, landmarks):
        # Get coordinates
        left_shoulder = landmarks['left_shoulder']
        right_shoulder = landmarks['right_shoulder']
        
        # Use average shoulder position for twist detection
        avg_shoulder_x = (left_shoulder[0] + right_shoulder[0]) / 2
        
        # Detect Russian twist motion
        if self.last_shoulder_x != 0:
            if avg_shoulder_x > self.last_shoulder_x + 0.02 and self.direction != "right":
                if self.direction == "left":
                    self.counter += 1
                    print(f"Russian twist count: {self.counter}")
                self.direction = "right"
                self.stage = "right"
            elif avg_shoulder_x < self.last_shoulder_x - 0.02 and self.direction != "left":
                self.direction = "left"
                self.stage = "left"
        
        self.last_shoulder_x = avg_shoulder_x

if __name__ == "__main__":
    exercise = RussianTwists()
    exercise.run()

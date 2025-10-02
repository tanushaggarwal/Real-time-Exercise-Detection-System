import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class CalfRaises(BaseExercise):
    def __init__(self):
        super().__init__("calf raises")
        self.last_heel_y = 0
        self.direction = None

    def detect_exercise(self, landmarks):
        # Get coordinates
        heel = landmarks['left_heel']
        ankle = landmarks['left_ankle']
        
        current_heel_y = heel[1]
        
        # Detect calf raise motion (heel going up and down)
        if self.last_heel_y != 0:
            if current_heel_y < self.last_heel_y - 0.02 and self.direction != "up":
                if self.direction == "down":
                    self.counter += 1
                    print(f"Calf raise count: {self.counter}")
                self.direction = "up"
                self.stage = "up"
            elif current_heel_y > self.last_heel_y + 0.02 and self.direction != "down":
                self.direction = "down"
                self.stage = "down"
        
        self.last_heel_y = current_heel_y

if __name__ == "__main__":
    exercise = CalfRaises()
    exercise.run()

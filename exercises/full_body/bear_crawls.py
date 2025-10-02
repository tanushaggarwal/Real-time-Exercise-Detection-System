import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class BearCrawls(BaseExercise):
    def __init__(self):
        super().__init__("bear crawls")
        self.last_knee_y = 0
        self.direction = None

    def detect_exercise(self, landmarks):
        # Get coordinates
        knee = landmarks['left_knee']
        hip = landmarks['left_hip']
        
        current_knee_y = knee[1]
        hip_y = hip[1]
        
        # Detect bear crawl motion (knee moving forward while maintaining low position)
        if self.last_knee_y != 0:
            if current_knee_y < hip_y - 0.05 and self.direction != "forward":
                if self.direction == "back":
                    self.counter += 1
                    print(f"Bear crawl step count: {self.counter}")
                self.direction = "forward"
                self.stage = "forward"
            elif current_knee_y > hip_y + 0.02 and self.direction != "back":
                self.direction = "back"
                self.stage = "back"
        
        self.last_knee_y = current_knee_y

if __name__ == "__main__":
    exercise = BearCrawls()
    exercise.run()

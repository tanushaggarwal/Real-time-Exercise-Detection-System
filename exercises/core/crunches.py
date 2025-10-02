import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class Crunches(BaseExercise):
    def __init__(self):
        super().__init__("crunches")
        self.max_angle = 160
        self.min_angle = 120

    def detect_exercise(self, landmarks):
        # Get coordinates
        shoulder = landmarks['left_shoulder']
        hip = landmarks['left_hip']
        knee = landmarks['left_knee']

        # Calculate angle
        angle = self.calculate_angle(shoulder, hip, knee)

        # Crunch counter logic (smaller range than sit-ups)
        if angle > self.max_angle:
            self.stage = "down"
        if angle < self.min_angle and self.stage == 'down':
            self.stage = "up"
            self.counter += 1
            print(f"Crunch count: {self.counter}")

if __name__ == "__main__":
    exercise = Crunches()
    exercise.run()

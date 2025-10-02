import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class TricepDips(BaseExercise):
    def __init__(self):
        super().__init__("tricep dips")
        self.max_angle = 160
        self.min_angle = 30

    def detect_exercise(self, landmarks):
        # Get coordinates
        shoulder = landmarks['left_shoulder']
        elbow = landmarks['left_elbow']
        wrist = landmarks['left_wrist']

        # Calculate angle
        angle = self.calculate_angle(shoulder, elbow, wrist)

        # Tricep dips counter logic
        if angle > self.max_angle:
            self.stage = "up"
        if angle < self.min_angle and self.stage == 'up':
            self.stage = "down"
            self.counter += 1
            print(f"Tricep dip count: {self.counter}")

if __name__ == "__main__":
    exercise = TricepDips()
    exercise.run()

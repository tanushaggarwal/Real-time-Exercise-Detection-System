import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class TricepExtensions(BaseExercise):
    def __init__(self):
        super().__init__("tricep extensions")
        self.max_angle = 160
        self.min_angle = 30

    def detect_exercise(self, landmarks):
        # Get coordinates for tricep extension detection
        shoulder = landmarks['left_shoulder']
        elbow = landmarks['left_elbow']
        wrist = landmarks['left_wrist']

        # Calculate angle between shoulder, elbow, and wrist
        angle = self.calculate_angle(shoulder, elbow, wrist)

        # Tricep extension counter logic
        if angle > self.max_angle:
            self.stage = "up"
        if angle < self.min_angle and self.stage == 'up':
            self.stage = "down"
            self.counter += 1
            print(f"Tricep extension count: {self.counter}")

if __name__ == "__main__":
    exercise = TricepExtensions()
    exercise.run()

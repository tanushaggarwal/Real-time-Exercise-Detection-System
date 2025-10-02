import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class LateralRaises(BaseExercise):
    def __init__(self):
        super().__init__("lateral raises")
        self.min_angle = 30
        self.max_angle = 160

    def detect_exercise(self, landmarks):
        # Get coordinates for lateral raise detection
        shoulder = landmarks['left_shoulder']
        elbow = landmarks['left_elbow']
        wrist = landmarks['left_wrist']

        # Calculate angle between shoulder, elbow, and wrist
        angle = self.calculate_angle(shoulder, elbow, wrist)

        # Lateral raise counter logic
        if angle < self.min_angle:
            self.stage = "up"
        if angle > self.max_angle and self.stage == 'up':
            self.stage = "down"
            self.counter += 1
            print(f"Lateral raise count: {self.counter}")

if __name__ == "__main__":
    exercise = LateralRaises()
    exercise.run()

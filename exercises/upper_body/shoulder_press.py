import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class ShoulderPress(BaseExercise):
    def __init__(self):
        super().__init__("shoulder press")
        self.max_angle = 160
        self.min_angle = 30

    def detect_exercise(self, landmarks):
        # Get coordinates
        shoulder = landmarks['left_shoulder']
        elbow = landmarks['left_elbow']
        wrist = landmarks['left_wrist']

        # Calculate angle
        angle = self.calculate_angle(shoulder, elbow, wrist)

        # Shoulder press counter logic
        if angle > self.max_angle:
            self.stage = "down"
        if angle < self.min_angle and self.stage == 'down':
            self.stage = "up"
            self.counter += 1
            print(f"Shoulder press count: {self.counter}")

if __name__ == "__main__":
    exercise = ShoulderPress()
    exercise.run()

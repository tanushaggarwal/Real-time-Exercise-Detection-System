import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class HipThrusts(BaseExercise):
    def __init__(self):
        super().__init__("hip thrusts")
        self.max_angle = 160
        self.min_angle = 100

    def detect_exercise(self, landmarks):
        # Get coordinates for hip thrust detection
        hip = landmarks['left_hip']
        knee = landmarks['left_knee']
        ankle = landmarks['left_ankle']

        # Calculate angle
        angle = self.calculate_angle(hip, knee, ankle)

        # Hip thrust counter logic
        if angle > self.max_angle:
            self.stage = "down"
        if angle < self.min_angle and self.stage == 'down':
            self.stage = "up"
            self.counter += 1
            print(f"Hip thrust count: {self.counter}")

if __name__ == "__main__":
    exercise = HipThrusts()
    exercise.run()

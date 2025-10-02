import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class SingleLegGluteBridges(BaseExercise):
    def __init__(self):
        super().__init__("single leg glute bridges")
        self.max_angle = 160
        self.min_angle = 100

    def detect_exercise(self, landmarks):
        # Get coordinates for single leg glute bridge detection
        hip = landmarks['left_hip']
        knee = landmarks['left_knee']
        ankle = landmarks['left_ankle']

        # Calculate angle
        angle = self.calculate_angle(hip, knee, ankle)

        # Single leg glute bridge counter logic
        if angle > self.max_angle:
            self.stage = "down"
        if angle < self.min_angle and self.stage == 'down':
            self.stage = "up"
            self.counter += 1
            print(f"Single leg glute bridge count: {self.counter}")

if __name__ == "__main__":
    exercise = SingleLegGluteBridges()
    exercise.run()

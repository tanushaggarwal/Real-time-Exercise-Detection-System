import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise
import time

class WallSits(BaseExercise):
    def __init__(self):
        super().__init__("wall sits")
        self.start_time = None
        self.is_sitting = False
        self.sit_threshold = 100  # degrees

    def detect_exercise(self, landmarks):
        # Get coordinates
        hip = landmarks['left_hip']
        knee = landmarks['left_knee']
        ankle = landmarks['left_ankle']

        # Calculate angle
        angle = self.calculate_angle(hip, knee, ankle)

        # Wall sit logic - count time in position
        if angle < self.sit_threshold and not self.is_sitting:
            self.is_sitting = True
            self.start_time = time.time()
            self.stage = "sitting"
        elif angle >= self.sit_threshold and self.is_sitting:
            if self.start_time:
                duration = time.time() - self.start_time
                self.counter += int(duration)  # Count seconds
                print(f"Wall sit duration: {int(duration)} seconds")
            self.is_sitting = False
            self.stage = "standing"

if __name__ == "__main__":
    exercise = WallSits()
    exercise.run()

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise
import time

class SidePlank(BaseExercise):
    def __init__(self):
        super().__init__("side plank")
        self.start_time = None
        self.is_planking = False
        self.plank_threshold = 10  # degrees deviation from side position

    def detect_exercise(self, landmarks):
        # Get coordinates
        shoulder = landmarks['left_shoulder']
        hip = landmarks['left_hip']
        ankle = landmarks['left_ankle']

        # Calculate angle for side plank alignment
        angle = self.calculate_angle(shoulder, hip, ankle)

        # Side plank logic - count time in proper position
        if (abs(angle - 90) < self.plank_threshold or abs(angle - 270) < self.plank_threshold) and not self.is_planking:
            self.is_planking = True
            self.start_time = time.time()
            self.stage = "planking"
        elif not (abs(angle - 90) < self.plank_threshold or abs(angle - 270) < self.plank_threshold) and self.is_planking:
            if self.start_time:
                duration = time.time() - self.start_time
                self.counter += int(duration)  # Count seconds
                print(f"Side plank duration: {int(duration)} seconds")
            self.is_planking = False
            self.stage = "rest"

if __name__ == "__main__":
    exercise = SidePlank()
    exercise.run()

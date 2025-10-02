import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise
import time

class Plank(BaseExercise):
    def __init__(self):
        super().__init__("plank")
        self.start_time = None
        self.is_planking = False
        self.plank_threshold = 10  # degrees deviation from straight line

    def detect_exercise(self, landmarks):
        # Get coordinates
        shoulder = landmarks['left_shoulder']
        hip = landmarks['left_hip']
        ankle = landmarks['left_ankle']

        # Calculate angle for plank alignment
        angle = self.calculate_angle(shoulder, hip, ankle)

        # Plank logic - count time in proper position
        if abs(angle - 180) < self.plank_threshold and not self.is_planking:
            self.is_planking = True
            self.start_time = time.time()
            self.stage = "planking"
        elif abs(angle - 180) >= self.plank_threshold and self.is_planking:
            if self.start_time:
                duration = time.time() - self.start_time
                self.counter += int(duration)  # Count seconds
                print(f"Plank duration: {int(duration)} seconds")
            self.is_planking = False
            self.stage = "rest"

if __name__ == "__main__":
    exercise = Plank()
    exercise.run()

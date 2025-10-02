import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class JumpingLunges(BaseExercise):
    def __init__(self):
        super().__init__("jumping lunges")
        self.max_angle = 160
        self.min_angle = 100

    def detect_exercise(self, landmarks):
        # Get coordinates
        hip = landmarks['left_hip']
        knee = landmarks['left_knee']
        ankle = landmarks['left_ankle']

        # Calculate angle
        angle = self.calculate_angle(hip, knee, ankle)

        # Jumping lunge counter logic
        if angle > self.max_angle:
            self.stage = "up"
        if angle < self.min_angle and self.stage == 'up':
            self.stage = "down"
            self.counter += 1
            print(f"Jumping lunge count: {self.counter}")

if __name__ == "__main__":
    exercise = JumpingLunges()
    exercise.run()

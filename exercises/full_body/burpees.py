import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class Burpees(BaseExercise):
    def __init__(self):
        super().__init__("burpees")
        self.phase = "standing"  # standing, squat, plank, pushup, jump
        self.max_angle = 160
        self.min_angle = 100

    def detect_exercise(self, landmarks):
        # Get coordinates
        hip = landmarks['left_hip']
        knee = landmarks['left_knee']
        ankle = landmarks['left_ankle']
        shoulder = landmarks['left_shoulder']
        elbow = landmarks['left_elbow']
        wrist = landmarks['left_wrist']

        # Calculate angles
        hip_angle = self.calculate_angle(hip, knee, ankle)
        arm_angle = self.calculate_angle(shoulder, elbow, wrist)

        # Burpee phase detection
        if self.phase == "standing" and hip_angle < self.min_angle:
            self.phase = "squat"
        elif self.phase == "squat" and hip_angle > self.max_angle:
            self.phase = "plank"
        elif self.phase == "plank" and arm_angle < 30:
            self.phase = "pushup"
        elif self.phase == "pushup" and arm_angle > 160:
            self.phase = "jump"
        elif self.phase == "jump" and hip_angle > self.max_angle:
            self.counter += 1
            print(f"Burpee count: {self.counter}")
            self.phase = "standing"

        self.stage = self.phase

if __name__ == "__main__":
    exercise = Burpees()
    exercise.run()

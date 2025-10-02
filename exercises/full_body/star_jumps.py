import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils.base_exercise import BaseExercise

class StarJumps(BaseExercise):
    def __init__(self):
        super().__init__("star jumps")
        self.last_shoulder_distance = 0
        self.direction = None

    def detect_exercise(self, landmarks):
        # Get coordinates
        left_shoulder = landmarks['left_shoulder']
        right_shoulder = landmarks['right_shoulder']
        left_wrist = landmarks['left_wrist']
        right_wrist = landmarks['right_wrist']
        
        # Calculate distance between shoulders and wrists
        shoulder_distance = abs(left_shoulder[0] - right_shoulder[0])
        wrist_distance = abs(left_wrist[0] - right_wrist[0])
        
        # Detect star jump motion (arms and legs spreading wide)
        if self.last_shoulder_distance != 0:
            if shoulder_distance > self.last_shoulder_distance + 0.05 and self.direction != "out":
                if self.direction == "in":
                    self.counter += 1
                    print(f"Star jump count: {self.counter}")
                self.direction = "out"
                self.stage = "star"
            elif shoulder_distance < self.last_shoulder_distance - 0.05 and self.direction != "in":
                self.direction = "in"
                self.stage = "center"
        
        self.last_shoulder_distance = shoulder_distance

if __name__ == "__main__":
    exercise = StarJumps()
    exercise.run()

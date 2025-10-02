import cv2
import mediapipe as mp
import numpy as np
from typing import Tuple, List, Optional

class BaseExercise:
    """
    Base class for all exercise detection implementations.
    Provides common functionality for pose detection, angle calculation, and UI rendering.
    """
    
    def __init__(self, exercise_name: str, min_detection_confidence: float = 0.5, min_tracking_confidence: float = 0.5):
        self.exercise_name = exercise_name
        self.counter = 0
        self.stage = None
        
        # Initialize MediaPipe
        self.mp_pose = mp.solutions.pose
        self.mp_drawing = mp.solutions.drawing_utils
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
        
        # Video capture
        self.cap = cv2.VideoCapture(0)
        
        # UI colors and styling
        self.colors = {
            'background': (245, 117, 16),
            'text_white': (255, 255, 255),
            'text_black': (0, 0, 0),
            'landmark_primary': (245, 117, 66),
            'landmark_secondary': (245, 66, 230)
        }
    
    def calculate_angle(self, a: List[float], b: List[float], c: List[float]) -> float:
        """
        Calculate the angle between three points.
        
        Args:
            a: First point [x, y]
            b: Middle point [x, y] 
            c: End point [x, y]
            
        Returns:
            Angle in degrees
        """
        a = np.array(a)
        b = np.array(b)
        c = np.array(c)

        radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
        angle = np.abs(radians*180.0/np.pi)

        if angle > 180.0:
            angle = 360 - angle

        return angle
    
    def get_landmarks(self, results) -> Optional[dict]:
        """
        Extract pose landmarks from MediaPipe results.
        
        Args:
            results: MediaPipe pose detection results
            
        Returns:
            Dictionary of landmark coordinates or None if no pose detected
        """
        try:
            landmarks = results.pose_landmarks.landmark
            return {
                'nose': [landmarks[self.mp_pose.PoseLandmark.NOSE.value].x, landmarks[self.mp_pose.PoseLandmark.NOSE.value].y],
                'left_eye': [landmarks[self.mp_pose.PoseLandmark.LEFT_EYE.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_EYE.value].y],
                'right_eye': [landmarks[self.mp_pose.PoseLandmark.RIGHT_EYE.value].x, landmarks[self.mp_pose.PoseLandmark.RIGHT_EYE.value].y],
                'left_ear': [landmarks[self.mp_pose.PoseLandmark.LEFT_EAR.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_EAR.value].y],
                'right_ear': [landmarks[self.mp_pose.PoseLandmark.RIGHT_EAR.value].x, landmarks[self.mp_pose.PoseLandmark.RIGHT_EAR.value].y],
                'left_shoulder': [landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].y],
                'right_shoulder': [landmarks[self.mp_pose.PoseLandmark.RIGHT_SHOULDER.value].x, landmarks[self.mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y],
                'left_elbow': [landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].y],
                'right_elbow': [landmarks[self.mp_pose.PoseLandmark.RIGHT_ELBOW.value].x, landmarks[self.mp_pose.PoseLandmark.RIGHT_ELBOW.value].y],
                'left_wrist': [landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].y],
                'right_wrist': [landmarks[self.mp_pose.PoseLandmark.RIGHT_WRIST.value].x, landmarks[self.mp_pose.PoseLandmark.RIGHT_WRIST.value].y],
                'left_hip': [landmarks[self.mp_pose.PoseLandmark.LEFT_HIP.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_HIP.value].y],
                'right_hip': [landmarks[self.mp_pose.PoseLandmark.RIGHT_HIP.value].x, landmarks[self.mp_pose.PoseLandmark.RIGHT_HIP.value].y],
                'left_knee': [landmarks[self.mp_pose.PoseLandmark.LEFT_KNEE.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_KNEE.value].y],
                'right_knee': [landmarks[self.mp_pose.PoseLandmark.RIGHT_KNEE.value].x, landmarks[self.mp_pose.PoseLandmark.RIGHT_KNEE.value].y],
                'left_ankle': [landmarks[self.mp_pose.PoseLandmark.LEFT_ANKLE.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_ANKLE.value].y],
                'right_ankle': [landmarks[self.mp_pose.PoseLandmark.RIGHT_ANKLE.value].x, landmarks[self.mp_pose.PoseLandmark.RIGHT_ANKLE.value].y],
                'left_heel': [landmarks[self.mp_pose.PoseLandmark.LEFT_HEEL.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_HEEL.value].y],
                'right_heel': [landmarks[self.mp_pose.PoseLandmark.RIGHT_HEEL.value].x, landmarks[self.mp_pose.PoseLandmark.RIGHT_HEEL.value].y],
                'left_foot_index': [landmarks[self.mp_pose.PoseLandmark.LEFT_FOOT_INDEX.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_FOOT_INDEX.value].y],
                'right_foot_index': [landmarks[self.mp_pose.PoseLandmark.RIGHT_FOOT_INDEX.value].x, landmarks[self.mp_pose.PoseLandmark.RIGHT_FOOT_INDEX.value].y]
            }
        except:
            return None
    
    def render_counter_ui(self, image: np.ndarray) -> np.ndarray:
        """
        Render the counter and stage UI on the image.
        
        Args:
            image: Input image
            
        Returns:
            Image with UI elements rendered
        """
        # Setup status box
        cv2.rectangle(image, (0, 0), (225, 73), self.colors['background'], -1)

        # Reps data
        cv2.putText(image, 'REPS', (15, 12), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, self.colors['text_black'], 1, cv2.LINE_AA)
        cv2.putText(image, str(self.counter), 
                    (10, 60), 
                    cv2.FONT_HERSHEY_SIMPLEX, 2, self.colors['text_white'], 2, cv2.LINE_AA)

        # Stage data
        cv2.putText(image, 'STAGE', (65, 12), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, self.colors['text_black'], 1, cv2.LINE_AA)
        cv2.putText(image, self.stage or 'None', 
                    (60, 60), 
                    cv2.FONT_HERSHEY_SIMPLEX, 2, self.colors['text_white'], 2, cv2.LINE_AA)
        
        # Exercise name
        cv2.putText(image, self.exercise_name.upper(), (250, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, self.colors['text_white'], 2, cv2.LINE_AA)

        return image
    
    def render_landmarks(self, image: np.ndarray, results) -> np.ndarray:
        """
        Render pose landmarks on the image.
        
        Args:
            image: Input image
            results: MediaPipe pose detection results
            
        Returns:
            Image with landmarks rendered
        """
        self.mp_drawing.draw_landmarks(
            image, 
            results.pose_landmarks, 
            self.mp_pose.POSE_CONNECTIONS,
            self.mp_drawing.DrawingSpec(color=self.colors['landmark_primary'], thickness=2, circle_radius=2), 
            self.mp_drawing.DrawingSpec(color=self.colors['landmark_secondary'], thickness=2, circle_radius=2)
        )
        return image
    
    def detect_exercise(self, landmarks: dict) -> None:
        """
        Abstract method to be implemented by each exercise class.
        This method should contain the specific logic for detecting the exercise.
        
        Args:
            landmarks: Dictionary of pose landmarks
        """
        raise NotImplementedError("Subclasses must implement detect_exercise method")
    
    def run(self) -> None:
        """
        Main method to run the exercise detection.
        """
        print(f"Starting {self.exercise_name} detection...")
        print("Press 'q' to quit")
        
        while self.cap.isOpened():
            ret, frame = self.cap.read()
            if not ret:
                break

            # Recolor image to RGB
            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image.flags.writeable = False

            # Make detection
            results = self.pose.process(image)

            # Recolor back to BGR
            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

            # Extract landmarks and detect exercise
            landmarks = self.get_landmarks(results)
            if landmarks:
                self.detect_exercise(landmarks)

            # Render UI and landmarks
            image = self.render_counter_ui(image)
            image = self.render_landmarks(image, results)

            # Display image
            cv2.imshow(f'{self.exercise_name.title()} Counter', image)

            # Quit on 'q' key press
            if cv2.waitKey(10) & 0xFF == ord('q'):
                break

        self.cleanup()
    
    def cleanup(self) -> None:
        """
        Clean up resources.
        """
        self.cap.release()
        cv2.destroyAllWindows()
        print(f"{self.exercise_name} session completed. Total reps: {self.counter}")

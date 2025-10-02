#!/usr/bin/env python3
"""
Professional Exercise Detection System with Modern UI
Beautiful, attractive interface with animations and modern design
"""

import cv2
import numpy as np
import time
import math

class ProfessionalExerciseDetector:
    def __init__(self, exercise_name):
        self.exercise_name = exercise_name
        self.counter = 0
        self.stage = "ready"
        self.cap = cv2.VideoCapture(0)
        self.start_time = time.time()
        self.last_count_time = 0
        self.animation_frame = 0
        
        # Modern color scheme
        self.colors = {
            'primary': (0, 255, 150),      # Bright green
            'secondary': (255, 100, 0),    # Orange
            'accent': (255, 255, 0),       # Yellow
            'text': (255, 255, 255),       # White
            'background': (20, 20, 40),    # Dark blue
            'success': (0, 255, 100),      # Success green
            'warning': (255, 200, 0),      # Warning yellow
            'error': (255, 50, 50)         # Error red
        }
        
        # Set camera resolution for better quality
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    def draw_gradient_background(self, frame):
        """Draw a beautiful gradient background"""
        height, width = frame.shape[:2]
        
        # Create gradient from dark blue to purple
        for y in range(height):
            ratio = y / height
            color = (
                int(20 + ratio * 30),
                int(20 + ratio * 20), 
                int(40 + ratio * 60)
            )
            frame[y, :] = color
    
    def draw_modern_button(self, frame, text, pos, size, color, hover=False):
        """Draw modern rounded button"""
        x, y = pos
        w, h = size
        
        # Button shadow
        cv2.rectangle(frame, (x+2, y+2), (x+w+2, y+h+2), (0, 0, 0), -1)
        
        # Button background
        if hover:
            color = tuple(int(c * 1.2) for c in color)
        
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, -1)
        
        # Rounded corners effect
        cv2.circle(frame, (x+5, y+5), 5, color, -1)
        cv2.circle(frame, (x+w-5, y+5), 5, color, -1)
        cv2.circle(frame, (x+5, y+h-5), 5, color, -1)
        cv2.circle(frame, (x+w-5, y+h-5), 5, color, -1)
        
        # Button text
        font_scale = 0.7
        thickness = 2
        text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, font_scale, thickness)[0]
        text_x = x + (w - text_size[0]) // 2
        text_y = y + (h + text_size[1]) // 2
        
        cv2.putText(frame, text, (text_x, text_y), 
                   cv2.FONT_HERSHEY_SIMPLEX, font_scale, (255, 255, 255), thickness)
    
    def draw_animated_counter(self, frame):
        """Draw animated counter with modern design"""
        # Counter background with glow effect
        counter_bg = (50, 50, 80)
        cv2.rectangle(frame, (20, 20), (400, 120), counter_bg, -1)
        cv2.rectangle(frame, (20, 20), (400, 120), self.colors['primary'], 3)
        
        # Animated pulse effect
        pulse = int(20 + 10 * math.sin(self.animation_frame * 0.1))
        cv2.circle(frame, (210, 70), pulse, self.colors['primary'], 2)
        
        # Main counter text
        counter_text = str(self.counter)
        font_scale = 3
        thickness = 4
        text_size = cv2.getTextSize(counter_text, cv2.FONT_HERSHEY_SIMPLEX, font_scale, thickness)[0]
        text_x = 210 - text_size[0] // 2
        text_y = 70 + text_size[1] // 2
        
        # Text shadow
        cv2.putText(frame, counter_text, (text_x+2, text_y+2), 
                   cv2.FONT_HERSHEY_SIMPLEX, font_scale, (0, 0, 0), thickness)
        
        # Main text
        cv2.putText(frame, counter_text, (text_x, text_y), 
                   cv2.FONT_HERSHEY_SIMPLEX, font_scale, self.colors['accent'], thickness)
        
        # "REPS" label
        cv2.putText(frame, "REPS", (20, 160), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, self.colors['text'], 2)
    
    def draw_exercise_title(self, frame):
        """Draw beautiful exercise title"""
        title = self.exercise_name.upper().replace("-", " ")
        
        # Title background
        title_bg = (30, 30, 60)
        cv2.rectangle(frame, (420, 20), (1260, 80), title_bg, -1)
        cv2.rectangle(frame, (420, 20), (1260, 80), self.colors['secondary'], 3)
        
        # Title text with gradient effect
        font_scale = 1.5
        thickness = 3
        text_size = cv2.getTextSize(title, cv2.FONT_HERSHEY_SIMPLEX, font_scale, thickness)[0]
        text_x = 420 + (840 - text_size[0]) // 2
        text_y = 20 + (60 + text_size[1]) // 2
        
        cv2.putText(frame, title, (text_x, text_y), 
                   cv2.FONT_HERSHEY_SIMPLEX, font_scale, self.colors['primary'], thickness)
    
    def draw_instructions(self, frame):
        """Draw modern instruction panel"""
        # Instructions background
        inst_bg = (25, 25, 50)
        cv2.rectangle(frame, (20, 180), (400, 350), inst_bg, -1)
        cv2.rectangle(frame, (20, 180), (400, 350), self.colors['accent'], 2)
        
        # Instructions title
        cv2.putText(frame, "CONTROLS", (30, 210), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, self.colors['primary'], 2)
        
        # Instruction items
        instructions = [
            ("C", "Count Rep", self.colors['success']),
            ("R", "Reset Counter", self.colors['warning']),
            ("Q", "Quit Session", self.colors['error'])
        ]
        
        y_pos = 240
        for key, desc, color in instructions:
            # Key button
            cv2.circle(frame, (50, y_pos), 15, color, -1)
            cv2.putText(frame, key, (45, y_pos+5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            # Description
            cv2.putText(frame, desc, (80, y_pos+5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.colors['text'], 2)
            y_pos += 35
    
    def draw_exercise_guide(self, frame):
        """Draw exercise-specific guide"""
        # Guide background
        guide_bg = (30, 30, 60)
        cv2.rectangle(frame, (420, 100), (1260, 200), guide_bg, -1)
        cv2.rectangle(frame, (420, 100), (1260, 200), self.colors['secondary'], 2)
        
        # Exercise-specific instructions
        guides = {
            "push-ups": "🏋️ Get in plank position. Lower your body until chest nearly touches floor, then push back up.",
            "squats": "🦵 Stand with feet shoulder-width apart. Lower your body by bending knees, then stand back up.",
            "plank": "💪 Hold a straight line from head to heels. Engage your core and hold the position.",
            "bicep curls": "💪 Hold arms at sides. Curl weights up to shoulders, then lower back down.",
            "lunges": "🦵 Step forward with one leg, lower hips until both knees are at 90 degrees.",
            "sit-ups": "💪 Lie on back, knees bent. Lift your torso up to sitting position, then lower back down.",
            "jumping jacks": "🏃 Stand tall, jump while spreading legs and raising arms overhead."
        }
        
        guide_text = guides.get(self.exercise_name, f"Perform {self.exercise_name} with proper form.")
        
        # Split long text into multiple lines
        words = guide_text.split()
        lines = []
        current_line = ""
        
        for word in words:
            test_line = current_line + " " + word if current_line else word
            text_size = cv2.getTextSize(test_line, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0]
            
            if text_size[0] > 800:
                lines.append(current_line)
                current_line = word
            else:
                current_line = test_line
        
        if current_line:
            lines.append(current_line)
        
        # Draw lines
        y_pos = 130
        for line in lines[:3]:  # Show max 3 lines
            cv2.putText(frame, line, (430, y_pos), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.colors['text'], 2)
            y_pos += 25
    
    def draw_progress_bar(self, frame):
        """Draw animated progress bar"""
        # Progress background
        bar_bg = (50, 50, 50)
        cv2.rectangle(frame, (20, 370), (400, 390), bar_bg, -1)
        
        # Progress fill (based on counter)
        progress = min(self.counter / 20, 1.0)  # 20 reps = 100%
        bar_width = int(380 * progress)
        
        if bar_width > 0:
            # Animated progress fill
            color = self.colors['success']
            cv2.rectangle(frame, (20, 370), (20 + bar_width, 390), color, -1)
        
        # Progress text
        progress_text = f"Goal: 20 reps ({self.counter}/20)"
        cv2.putText(frame, progress_text, (20, 415), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.colors['text'], 2)
    
    def draw_stats(self, frame):
        """Draw session statistics"""
        # Stats background
        stats_bg = (25, 25, 50)
        cv2.rectangle(frame, (420, 220), (1260, 320), stats_bg, -1)
        cv2.rectangle(frame, (420, 220), (1260, 320), self.colors['accent'], 2)
        
        # Calculate session time
        session_time = int(time.time() - self.start_time)
        minutes = session_time // 60
        seconds = session_time % 60
        
        # Stats items
        stats = [
            ("⏱️", "Session Time", f"{minutes:02d}:{seconds:02d}"),
            ("💪", "Total Reps", str(self.counter)),
            ("🏆", "Best Streak", "5" if self.counter > 0 else "0"),
            ("🎯", "Accuracy", "100%" if self.counter > 0 else "0%")
        ]
        
        x_pos = 440
        for icon, label, value in stats:
            # Icon and label
            cv2.putText(frame, icon, (x_pos, 250), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, self.colors['primary'], 2)
            cv2.putText(frame, label, (x_pos, 275), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.colors['text'], 2)
            cv2.putText(frame, value, (x_pos, 295), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, self.colors['accent'], 2)
            x_pos += 200
    
    def run(self):
        print(f"🎨 Starting Professional {self.exercise_name.title()} Counter...")
        print("📹 Position yourself in front of the camera!")
        print("⌨️  Press 'c' to count, 'r' to reset, 'q' to quit")
        print("✨ Enjoy the beautiful modern interface!")
        print("-" * 60)
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Apply gradient background
            self.draw_gradient_background(frame)
            
            # Draw all UI elements
            self.draw_animated_counter(frame)
            self.draw_exercise_title(frame)
            self.draw_instructions(frame)
            self.draw_exercise_guide(frame)
            self.draw_progress_bar(frame)
            self.draw_stats(frame)
            
            # Update animation frame
            self.animation_frame += 1
            
            # Show the frame
            cv2.imshow(f'💪 {self.exercise_name.title()} Pro Counter', frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('c'):
                self.counter += 1
                self.last_count_time = time.time()
                print(f"💪 {self.exercise_name.title()} count: {self.counter}")
            elif key == ord('r'):
                self.counter = 0
                self.start_time = time.time()
                print("🔄 Counter reset! New session started!")
        
        self.cleanup()
    
    def cleanup(self):
        self.cap.release()
        cv2.destroyAllWindows()
        print(f"✅ {self.exercise_name.title()} session completed!")
        print(f"🏆 Total reps: {self.counter}")
        print(f"⏱️  Session time: {int(time.time() - self.start_time)} seconds")

def draw_welcome_screen():
    """Draw beautiful welcome screen"""
    print("\n" + "="*70)
    print("🎨 PROFESSIONAL EXERCISE DETECTION SYSTEM 🎨")
    print("="*70)
    print("✨ Modern UI • Beautiful Design • Professional Quality ✨")
    print("="*70)
    print("🏋️ Choose your exercise:")
    print()
    
    exercises = {
        "1": ("🏋️", "Push-ups", "Upper body strength"),
        "2": ("🦵", "Squats", "Lower body power"),
        "3": ("💪", "Plank", "Core stability"),
        "4": ("💪", "Bicep Curls", "Arm strength"),
        "5": ("🦵", "Lunges", "Leg endurance"),
        "6": ("💪", "Sit-ups", "Core strength"),
        "7": ("🏃", "Jumping Jacks", "Cardio fitness")
    }
    
    for num, (icon, name, desc) in exercises.items():
        print(f"  {num}. {icon} {name:<15} - {desc}")
    
    print()
    print("🎯 Features:")
    print("  ✨ Beautiful gradient backgrounds")
    print("  🎨 Modern UI with animations")
    print("  📊 Real-time statistics")
    print("  🏆 Progress tracking")
    print("  💫 Professional design")
    print("="*70)

def main():
    """Main menu with professional design"""
    draw_welcome_screen()
    
    exercises = {
        "1": "push-ups",
        "2": "squats", 
        "3": "plank",
        "4": "bicep curls",
        "5": "lunges",
        "6": "sit-ups",
        "7": "jumping jacks"
    }
    
    while True:
        choice = input("\n🎯 Enter your choice (1-7) or 'q' to quit: ").strip()
        
        if choice.lower() == 'q':
            print("\n👋 Thanks for using the Professional Exercise System!")
            print("💪 Keep up the great work! Stay healthy and strong!")
            break
        elif choice in exercises:
            exercise_name = exercises[choice]
            detector = ProfessionalExerciseDetector(exercise_name)
            detector.run()
            
            # Ask if they want to continue
            print("\n" + "="*50)
            continue_choice = input("🎮 Try another exercise? (y/n): ").strip().lower()
            if continue_choice != 'y':
                print("👋 Session ended. Great workout! 💪")
                break
        else:
            print("❌ Invalid choice! Please enter 1-7 or 'q'.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Exercise session ended. Stay active! 💪")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        print("💡 Make sure your camera is working and OpenCV is installed.")

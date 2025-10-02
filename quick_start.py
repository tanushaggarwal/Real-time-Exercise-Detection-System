#!/usr/bin/env python3
"""
Quick Start Script for Real-time Exercise Detection System
This script provides a simplified way to run popular exercises quickly.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def quick_exercises():
    """Run a quick workout with popular exercises."""
    print("🏃‍♂️ QUICK WORKOUT MODE 🏃‍♂️")
    print("=" * 40)
    print("Choose a quick workout:")
    print("1. Upper Body Blast (5 exercises)")
    print("2. Lower Body Power (5 exercises)")
    print("3. Core Crusher (5 exercises)")
    print("4. Full Body HIIT (5 exercises)")
    print("5. Custom Quick Exercise")
    print("6. Back to Main Menu")
    print("=" * 40)
    
    choice = input("Enter your choice (1-6): ").strip()
    
    if choice == "1":
        upper_body_quick()
    elif choice == "2":
        lower_body_quick()
    elif choice == "3":
        core_quick()
    elif choice == "4":
        full_body_quick()
    elif choice == "5":
        custom_quick()
    elif choice == "6":
        return
    else:
        print("❌ Invalid choice!")
        quick_exercises()

def run_exercise(exercise_path, class_name, exercise_name, duration_minutes=2):
    """Run a single exercise for a specified duration."""
    try:
        print(f"\n🚀 Starting {exercise_name} - {duration_minutes} minutes")
        print("📹 Make sure your webcam is working!")
        print("⌨️  Press 'q' to quit early")
        print("-" * 50)
        
        # Import the exercise class
        spec = __import__('importlib.util', fromlist=['spec_from_file_location']).spec_from_file_location("exercise_module", exercise_path)
        module = __import__('importlib.util', fromlist=['module_from_spec']).module_from_spec(spec)
        spec.loader.exec_module(module)
        ExerciseClass = getattr(module, class_name)
        
        # Run the exercise
        exercise = ExerciseClass()
        exercise.run()
        
    except Exception as e:
        print(f"❌ Error running {exercise_name}: {e}")

def upper_body_quick():
    """Quick upper body workout."""
    exercises = [
        ("exercises/upper_body/pushup.py", "Pushup", "Push-ups"),
        ("exercises/upper_body/bicep_curl.py", "BicepCurl", "Bicep Curls"),
        ("exercises/upper_body/tricep_dips.py", "TricepDips", "Tricep Dips"),
        ("exercises/upper_body/shoulder_press.py", "ShoulderPress", "Shoulder Press"),
        ("exercises/upper_body/lateral_raises.py", "LateralRaises", "Lateral Raises")
    ]
    
    print("\n💪 UPPER BODY QUICK WORKOUT 💪")
    print("Do 10-15 reps of each exercise:")
    
    for path, class_name, name in exercises:
        print(f"\n🎯 Next: {name}")
        input("Press Enter when ready...")
        run_exercise(path, class_name, name, 1)

def lower_body_quick():
    """Quick lower body workout."""
    exercises = [
        ("exercises/lower_body/squat.py", "Squat", "Squats"),
        ("exercises/lower_body/lunges.py", "Lunges", "Lunges"),
        ("exercises/lower_body/calf_raises.py", "CalfRaises", "Calf Raises"),
        ("exercises/lower_body/glute_bridges.py", "GluteBridges", "Glute Bridges"),
        ("exercises/lower_body/high_knees.py", "HighKnees", "High Knees")
    ]
    
    print("\n🦵 LOWER BODY QUICK WORKOUT 🦵")
    print("Do 10-15 reps of each exercise:")
    
    for path, class_name, name in exercises:
        print(f"\n🎯 Next: {name}")
        input("Press Enter when ready...")
        run_exercise(path, class_name, name, 1)

def core_quick():
    """Quick core workout."""
    exercises = [
        ("exercises/core/situps.py", "Situps", "Sit-ups"),
        ("exercises/core/crunches.py", "Crunches", "Crunches"),
        ("exercises/core/russian_twists.py", "RussianTwists", "Russian Twists"),
        ("exercises/core/plank.py", "Plank", "Plank Hold"),
        ("exercises/core/mountain_climbers.py", "MountainClimbers", "Mountain Climbers")
    ]
    
    print("\n💪 CORE QUICK WORKOUT 💪")
    print("Do 10-15 reps of each exercise (30 seconds for Plank):")
    
    for path, class_name, name in exercises:
        print(f"\n🎯 Next: {name}")
        input("Press Enter when ready...")
        duration = 0.5 if "Plank" in name else 1
        run_exercise(path, class_name, name, duration)

def full_body_quick():
    """Quick full body HIIT workout."""
    exercises = [
        ("exercises/full_body/jumping_jacks.py", "JumpingJacksFull", "Jumping Jacks"),
        ("exercises/full_body/jump_squats.py", "JumpSquats", "Jump Squats"),
        ("exercises/full_body/mountain_climbers.py", "MountainClimbersFull", "Mountain Climbers"),
        ("exercises/full_body/high_knees.py", "HighKneesFull", "High Knees"),
        ("exercises/full_body/burpees.py", "Burpees", "Burpees")
    ]
    
    print("\n🔥 FULL BODY HIIT QUICK WORKOUT 🔥")
    print("Do 30 seconds of each exercise with 10 seconds rest:")
    
    for path, class_name, name in exercises:
        print(f"\n🎯 Next: {name}")
        input("Press Enter when ready...")
        run_exercise(path, class_name, name, 0.5)

def custom_quick():
    """Run a single custom exercise."""
    print("\n🎯 CUSTOM QUICK EXERCISE 🎯")
    print("Popular exercises:")
    
    popular = [
        ("Push-ups", "exercises/upper_body/pushup.py", "Pushup"),
        ("Squats", "exercises/lower_body/squat.py", "Squat"),
        ("Plank", "exercises/core/plank.py", "Plank"),
        ("Jumping Jacks", "exercises/lower_body/jumping_jacks.py", "JumpingJacks"),
        ("Burpees", "exercises/full_body/burpees.py", "Burpees"),
        ("Mountain Climbers", "exercises/core/mountain_climbers.py", "MountainClimbers")
    ]
    
    for i, (name, _, _) in enumerate(popular, 1):
        print(f"{i}. {name}")
    
    choice = input("\nChoose an exercise (1-6): ").strip()
    
    try:
        index = int(choice) - 1
        if 0 <= index < len(popular):
            name, path, class_name = popular[index]
            run_exercise(path, class_name, name, 2)
        else:
            print("❌ Invalid choice!")
    except ValueError:
        print("❌ Please enter a valid number!")

if __name__ == "__main__":
    try:
        quick_exercises()
    except KeyboardInterrupt:
        print("\n\n👋 Quick workout ended. Stay active! 💪")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        print("Please check your setup and try again.")

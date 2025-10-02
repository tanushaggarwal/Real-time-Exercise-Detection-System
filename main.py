#!/usr/bin/env python3
"""
Real-time Exercise Detection and Counter for Home Workouts
Main interface for running all 60 exercises with a user-friendly menu system.
"""

import sys
import os
import importlib.util

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def load_exercise_class(module_path, class_name):
    """Dynamically load an exercise class from a module."""
    try:
        spec = importlib.util.spec_from_file_location("exercise_module", module_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return getattr(module, class_name)
    except Exception as e:
        print(f"Error loading {class_name}: {e}")
        return None

def display_menu():
    """Display the main menu."""
    print("\n" + "="*60)
    print("🏋️  REAL-TIME EXERCISE DETECTION AND COUNTER 🏋️")
    print("="*60)
    print("Choose an exercise category:")
    print("1. Upper Body Exercises (15 exercises)")
    print("2. Lower Body Exercises (14 exercises)")
    print("3. Core Exercises (15 exercises)")
    print("4. Full Body & Cardio Exercises (16 exercises)")
    print("5. Quick Start - Popular Exercises")
    print("6. Exit")
    print("="*60)

def display_upper_body_menu():
    """Display upper body exercises menu."""
    exercises = [
        ("Push-ups", "exercises/upper_body/pushup.py", "Pushup"),
        ("Bicep Curls", "exercises/upper_body/bicep_curl.py", "BicepCurl"),
        ("Tricep Dips", "exercises/upper_body/tricep_dips.py", "TricepDips"),
        ("Shoulder Press", "exercises/upper_body/shoulder_press.py", "ShoulderPress"),
        ("Lateral Raises", "exercises/upper_body/lateral_raises.py", "LateralRaises"),
        ("Front Raises", "exercises/upper_body/front_raises.py", "FrontRaises"),
        ("Pull-ups", "exercises/upper_body/pull_ups.py", "PullUps"),
        ("Chest Press", "exercises/upper_body/chest_press.py", "ChestPress"),
        ("Overhead Press", "exercises/upper_body/overhead_press.py", "OverheadPress"),
        ("Arm Circles", "exercises/upper_body/arm_circles.py", "ArmCircles"),
        ("Tricep Extensions", "exercises/upper_body/tricep_extensions.py", "TricepExtensions"),
        ("Hammer Curls", "exercises/upper_body/hammer_curls.py", "HammerCurls"),
        ("Concentration Curls", "exercises/upper_body/concentration_curls.py", "ConcentrationCurls"),
        ("Reverse Flyes", "exercises/upper_body/reverse_flyes.py", "ReverseFlyes"),
        ("Face Pulls", "exercises/upper_body/face_pulls.py", "FacePulls")
    ]
    
    print("\n🏋️ UPPER BODY EXERCISES 🏋️")
    print("-" * 40)
    for i, (name, _, _) in enumerate(exercises, 1):
        print(f"{i:2d}. {name}")
    print("16. Back to Main Menu")
    
    return exercises

def display_lower_body_menu():
    """Display lower body exercises menu."""
    exercises = [
        ("Squats", "exercises/lower_body/squat.py", "Squat"),
        ("Lunges", "exercises/lower_body/lunges.py", "Lunges"),
        ("Jumping Jacks", "exercises/lower_body/jumping_jacks.py", "JumpingJacks"),
        ("Calf Raises", "exercises/lower_body/calf_raises.py", "CalfRaises"),
        ("Wall Sits", "exercises/lower_body/wall_sits.py", "WallSits"),
        ("Single Leg Squats", "exercises/lower_body/single_leg_squats.py", "SingleLegSquats"),
        ("Side Lunges", "exercises/lower_body/side_lunges.py", "SideLunges"),
        ("Reverse Lunges", "exercises/lower_body/reverse_lunges.py", "ReverseLunges"),
        ("Step-ups", "exercises/lower_body/step_ups.py", "StepUps"),
        ("Glute Bridges", "exercises/lower_body/glute_bridges.py", "GluteBridges"),
        ("Hip Thrusts", "exercises/lower_body/hip_thrusts.py", "HipThrusts"),
        ("Single Leg Glute Bridges", "exercises/lower_body/single_leg_glute_bridges.py", "SingleLegGluteBridges"),
        ("Side Steps", "exercises/lower_body/side_steps.py", "SideSteps"),
        ("High Knees", "exercises/lower_body/high_knees.py", "HighKnees"),
        ("Butt Kicks", "exercises/lower_body/butt_kicks.py", "ButtKicks")
    ]
    
    print("\n🦵 LOWER BODY EXERCISES 🦵")
    print("-" * 40)
    for i, (name, _, _) in enumerate(exercises, 1):
        print(f"{i:2d}. {name}")
    print("16. Back to Main Menu")
    
    return exercises

def display_core_menu():
    """Display core exercises menu."""
    exercises = [
        ("Sit-ups", "exercises/core/situps.py", "Situps"),
        ("Plank", "exercises/core/plank.py", "Plank"),
        ("Mountain Climbers", "exercises/core/mountain_climbers.py", "MountainClimbers"),
        ("Crunches", "exercises/core/crunches.py", "Crunches"),
        ("Russian Twists", "exercises/core/russian_twists.py", "RussianTwists"),
        ("Leg Raises", "exercises/core/leg_raises.py", "LegRaises"),
        ("Bicycle Crunches", "exercises/core/bicycle_crunches.py", "BicycleCrunches"),
        ("Dead Bug", "exercises/core/dead_bug.py", "DeadBug"),
        ("Bird Dog", "exercises/core/bird_dog.py", "BirdDog"),
        ("Side Plank", "exercises/core/side_plank.py", "SidePlank"),
        ("Hip Dips", "exercises/core/hip_dips.py", "HipDips"),
        ("Pike Push-ups", "exercises/core/pike_pushups.py", "PikePushups"),
        ("Flutter Kicks", "exercises/core/flutter_kicks.py", "FlutterKicks"),
        ("V-ups", "exercises/core/v_ups.py", "VUps")
    ]
    
    print("\n💪 CORE EXERCISES 💪")
    print("-" * 40)
    for i, (name, _, _) in enumerate(exercises, 1):
        print(f"{i:2d}. {name}")
    print("15. Back to Main Menu")
    
    return exercises

def display_full_body_menu():
    """Display full body and cardio exercises menu."""
    exercises = [
        ("Jump Squats", "exercises/full_body/jump_squats.py", "JumpSquats"),
        ("Jumping Lunges", "exercises/full_body/jumping_lunges.py", "JumpingLunges"),
        ("Burpees", "exercises/full_body/burpees.py", "Burpees"),
        ("Mountain Climbers", "exercises/full_body/mountain_climbers_full.py", "MountainClimbersFull"),
        ("High Knees", "exercises/full_body/high_knees_full.py", "HighKneesFull"),
        ("Jumping Jacks", "exercises/full_body/jumping_jacks_full.py", "JumpingJacksFull"),
        ("Star Jumps", "exercises/full_body/star_jumps.py", "StarJumps"),
        ("Bear Crawls", "exercises/full_body/bear_crawls.py", "BearCrawls"),
        ("Crab Walks", "exercises/full_body/crab_walks.py", "CrabWalks"),
        ("Dumbbell Rows", "exercises/full_body/dumbbell_rows.py", "DumbbellRows"),
        ("Goblet Squats", "exercises/full_body/goblet_squats.py", "GobletSquats"),
        ("Turkish Get-ups", "exercises/full_body/turkish_get_ups.py", "TurkishGetUps"),
        ("Kettlebell Swings", "exercises/full_body/kettlebell_swings.py", "KettlebellSwings"),
        ("Deadlifts", "exercises/full_body/deadlifts.py", "Deadlifts"),
        ("Romanian Deadlifts", "exercises/full_body/romanian_deadlifts.py", "RomanianDeadlifts")
    ]
    
    print("\n🔥 FULL BODY & CARDIO EXERCISES 🔥")
    print("-" * 40)
    for i, (name, _, _) in enumerate(exercises, 1):
        print(f"{i:2d}. {name}")
    print("16. Back to Main Menu")
    
    return exercises

def display_quick_start_menu():
    """Display quick start menu with popular exercises."""
    popular_exercises = [
        ("Push-ups", "exercises/upper_body/pushup.py", "Pushup"),
        ("Squats", "exercises/lower_body/squat.py", "Squat"),
        ("Plank", "exercises/core/plank.py", "Plank"),
        ("Jumping Jacks", "exercises/lower_body/jumping_jacks.py", "JumpingJacks"),
        ("Burpees", "exercises/full_body/burpees.py", "Burpees"),
        ("Mountain Climbers", "exercises/core/mountain_climbers.py", "MountainClimbers"),
        ("High Knees", "exercises/lower_body/high_knees.py", "HighKnees"),
        ("Bicep Curls", "exercises/upper_body/bicep_curl.py", "BicepCurl"),
        ("Lunges", "exercises/lower_body/lunges.py", "Lunges"),
        ("Sit-ups", "exercises/core/situps.py", "Situps")
    ]
    
    print("\n⚡ QUICK START - POPULAR EXERCISES ⚡")
    print("-" * 40)
    for i, (name, _, _) in enumerate(popular_exercises, 1):
        print(f"{i:2d}. {name}")
    print("11. Back to Main Menu")
    
    return popular_exercises

def run_exercise(exercise_path, class_name, exercise_name):
    """Run a specific exercise."""
    try:
        print(f"\n🚀 Starting {exercise_name}...")
        print("📹 Make sure your webcam is working and you're in frame!")
        print("⌨️  Press 'q' to quit the exercise")
        print("-" * 50)
        
        # Load and run the exercise
        ExerciseClass = load_exercise_class(exercise_path, class_name)
        if ExerciseClass:
            exercise = ExerciseClass()
            exercise.run()
        else:
            print(f"❌ Could not load {exercise_name}")
            
    except KeyboardInterrupt:
        print(f"\n⏹️  {exercise_name} stopped by user")
    except Exception as e:
        print(f"❌ Error running {exercise_name}: {e}")
    finally:
        print(f"\n✅ {exercise_name} session completed!")
        input("Press Enter to continue...")

def main():
    """Main function to run the exercise detection system."""
    print("🎯 Welcome to the Real-time Exercise Detection System!")
    print("📋 This system can detect and count 60 different home gym exercises")
    print("🎥 Make sure you have a webcam connected and good lighting")
    
    while True:
        try:
            display_menu()
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == "1":
                # Upper Body Exercises
                exercises = display_upper_body_menu()
                ex_choice = input("\nChoose an exercise (1-16): ").strip()
                
                try:
                    ex_index = int(ex_choice) - 1
                    if 0 <= ex_index < len(exercises):
                        name, path, class_name = exercises[ex_index]
                        run_exercise(path, class_name, name)
                    elif ex_index == len(exercises):
                        continue  # Back to main menu
                    else:
                        print("❌ Invalid choice!")
                except ValueError:
                    print("❌ Please enter a valid number!")
                    
            elif choice == "2":
                # Lower Body Exercises
                exercises = display_lower_body_menu()
                ex_choice = input("\nChoose an exercise (1-16): ").strip()
                
                try:
                    ex_index = int(ex_choice) - 1
                    if 0 <= ex_index < len(exercises):
                        name, path, class_name = exercises[ex_index]
                        run_exercise(path, class_name, name)
                    elif ex_index == len(exercises):
                        continue  # Back to main menu
                    else:
                        print("❌ Invalid choice!")
                except ValueError:
                    print("❌ Please enter a valid number!")
                    
            elif choice == "3":
                # Core Exercises
                exercises = display_core_menu()
                ex_choice = input("\nChoose an exercise (1-15): ").strip()
                
                try:
                    ex_index = int(ex_choice) - 1
                    if 0 <= ex_index < len(exercises):
                        name, path, class_name = exercises[ex_index]
                        run_exercise(path, class_name, name)
                    elif ex_index == len(exercises):
                        continue  # Back to main menu
                    else:
                        print("❌ Invalid choice!")
                except ValueError:
                    print("❌ Please enter a valid number!")
                    
            elif choice == "4":
                # Full Body & Cardio Exercises
                exercises = display_full_body_menu()
                ex_choice = input("\nChoose an exercise (1-16): ").strip()
                
                try:
                    ex_index = int(ex_choice) - 1
                    if 0 <= ex_index < len(exercises):
                        name, path, class_name = exercises[ex_index]
                        run_exercise(path, class_name, name)
                    elif ex_index == len(exercises):
                        continue  # Back to main menu
                    else:
                        print("❌ Invalid choice!")
                except ValueError:
                    print("❌ Please enter a valid number!")
                    
            elif choice == "5":
                # Quick Start
                exercises = display_quick_start_menu()
                ex_choice = input("\nChoose an exercise (1-11): ").strip()
                
                try:
                    ex_index = int(ex_choice) - 1
                    if 0 <= ex_index < len(exercises):
                        name, path, class_name = exercises[ex_index]
                        run_exercise(path, class_name, name)
                    elif ex_index == len(exercises):
                        continue  # Back to main menu
                    else:
                        print("❌ Invalid choice!")
                except ValueError:
                    print("❌ Please enter a valid number!")
                    
            elif choice == "6":
                print("\n👋 Thank you for using the Exercise Detection System!")
                print("💪 Keep up the great work with your home workouts!")
                break
                
            else:
                print("❌ Invalid choice! Please enter 1-6.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Keep exercising!")
            break
        except Exception as e:
            print(f"❌ An error occurred: {e}")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()

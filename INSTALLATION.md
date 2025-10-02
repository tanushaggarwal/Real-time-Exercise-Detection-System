# Installation Guide

## Prerequisites

- Python 3.7 or higher
- Webcam or camera device
- Good lighting conditions for best detection accuracy

## Quick Installation

1. **Clone or download the project**
   ```bash
   git clone https://github.com/yourusername/Real-time-Exercise-Detection-and-Counter-for-Home-Workouts.git
   cd Real-time-Exercise-Detection-and-Counter-for-Home-Workouts
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv exercise_env
   
   # On Windows:
   exercise_env\Scripts\activate
   
   # On macOS/Linux:
   source exercise_env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

## Alternative Installation Methods

### Using pip (if published to PyPI)
```bash
pip install exercise-detection-system
```

### Using setup.py
```bash
python setup.py install
```

## System Requirements

### Hardware
- **Camera**: Built-in webcam or USB camera
- **RAM**: Minimum 4GB (8GB recommended)
- **CPU**: Any modern processor (Intel i3/AMD Ryzen 3 or better recommended)
- **Storage**: 100MB free space

### Software
- **Operating System**: Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **Python**: 3.7 or higher
- **Camera drivers**: Usually included with OS

## Dependencies

The system requires the following Python packages:

- **opencv-python** (>=4.5.0): Computer vision library for video processing
- **mediapipe** (>=0.8.9): Google's framework for building ML pipelines
- **numpy** (>=1.21.0): Numerical computing library

## Troubleshooting

### Common Issues

1. **Camera not detected**
   - Ensure your camera is connected and not being used by another application
   - Check camera permissions in your operating system
   - Try running with administrator/sudo privileges

2. **Import errors**
   - Make sure you're using the correct Python version (3.7+)
   - Verify all dependencies are installed: `pip list`
   - Try reinstalling dependencies: `pip install -r requirements.txt --force-reinstall`

3. **Poor detection accuracy**
   - Ensure good lighting conditions
   - Position yourself 3-6 feet from the camera
   - Wear contrasting clothing
   - Make sure your full body is visible in the frame

4. **Performance issues**
   - Close other applications using the camera
   - Reduce video resolution in your camera settings
   - Ensure adequate system resources

### Platform-Specific Issues

#### Windows
- If you get DLL errors, install Visual C++ Redistributable
- For webcam issues, check Device Manager for camera status

#### macOS
- Grant camera permissions in System Preferences > Security & Privacy
- If using a virtual environment, ensure it's activated

#### Linux
- Install additional dependencies if needed:
  ```bash
  sudo apt-get install python3-opencv libglib2.0-0 libsm6 libxext6 libxrender-dev libgomp1
  ```

## Verification

After installation, verify everything works:

1. Run the main application:
   ```bash
   python main.py
   ```

2. Select "Quick Start" and try "Push-ups"

3. Ensure you can see yourself in the camera feed with pose landmarks

4. Perform a few repetitions to test counting accuracy

## Getting Help

If you encounter issues:

1. Check this troubleshooting guide
2. Review the README.md for usage instructions
3. Check the GitHub issues page
4. Create a new issue with:
   - Your operating system
   - Python version
   - Error messages
   - Steps to reproduce the problem

## Uninstallation

To remove the system:

1. **If installed via pip**:
   ```bash
   pip uninstall exercise-detection-system
   ```

2. **If using virtual environment**:
   ```bash
   deactivate
   rm -rf exercise_env  # On macOS/Linux
   rmdir /s exercise_env  # On Windows
   ```

3. **Manual removal**: Delete the project folder

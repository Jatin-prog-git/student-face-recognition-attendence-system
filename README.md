# Face Recognition Attendance Management System

This project is a simple attendance system using face recognition, OpenCV, and Python. It allows capturing faces, training a model, and marking attendance in real-time.

## Features
- Capture faces from webcam
- Train face recognition model
- Recognize faces and mark attendance
- Store attendance in CSV format

## Requirements
- Python 3.x
- OpenCV
- Numpy

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Capture faces:
   ```bash
   python src/capture_faces.py
   ```
3. Train model:
   ```bash
   python src/train_model.py
   ```
4. Run face recognition:
   ```bash
   python src/recognize.py
   ```

Press 'q' to quit the webcam during recognition.


## MAC COMMAND AND SETUP

Mac Commands

Create virtual environment

python3 -m venv venv


Activate virtual environment

source venv/bin/activate


Install required packages

pip install opencv-python opencv-contrib-python numpy


Run capture_faces.py

python3 src/capture_faces.py


Run train_model.py

python3 src/train_model.py


Run recognize.py

python3 src/recognize.py

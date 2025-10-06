import cv2
import numpy as np
import os
from datetime import datetime
import csv

def mark_attendance(name):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    attendance_dir = os.path.join(base_dir, "..", "attendance")
    os.makedirs(attendance_dir, exist_ok=True)
    file = os.path.join(attendance_dir, "attendance.csv")

    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M")

    if os.path.exists(file):
        with open(file, 'r') as f:
            lines = f.readlines()
            for line in lines:
                if name in line and date_str in line:
                    return False  # Already marked today

    with open(file, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([name, date_str, time_str])
    print(f"Attendance marked for {name}")
    return True

def recognize():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    model_dir = os.path.join(base_dir, "..", "models")
    model_path = os.path.join(model_dir, "face_recognizer.yml")

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(model_path)

    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    cap = cv2.VideoCapture(0)

    data_dir = os.path.join(base_dir, "..", "data", "faces")
    label_map = {}
    current_label = 0
    for person in os.listdir(data_dir):
        person_path = os.path.join(data_dir, person)
        if not os.path.isdir(person_path):
            continue
        label_map[current_label] = person
        current_label += 1

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            face = gray[y:y+h, x:x+w]
            id_, conf = recognizer.predict(face)
            if conf < 70:
                name = label_map.get(id_, "Unknown")
                if mark_attendance(name):  # Only stop if new attendance is marked
                    cv2.putText(frame, name, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                    cv2.imshow("Face Recognition", frame)
                    cv2.waitKey(2000)  # Show for 2 seconds
                    cap.release()
                    cv2.destroyAllWindows()
                    return
            else:
                cv2.putText(frame, "Unknown", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        cv2.imshow("Face Recognition", frame)

        # fallback: manual quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    recognize()

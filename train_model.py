import cv2
import numpy as np
import os

def train_model():
    recognizer = cv2.face.LBPHFaceRecognizer_create()

    # Get the base directory where this script is located
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "..", "data", "faces")
    model_dir = os.path.join(base_dir, "..", "models")

    faces = []
    labels = []
    label_map = {}
    current_label = 0

    for person in os.listdir(data_dir):
        person_path = os.path.join(data_dir, person)
        if not os.path.isdir(person_path):
            continue
        label_map[current_label] = person
        for image_name in os.listdir(person_path):
            img_path = os.path.join(person_path, image_name)
            img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            if img is not None:
                faces.append(img)
                labels.append(current_label)
        current_label += 1

    if faces:
        recognizer.train(faces, np.array(labels))
        os.makedirs(model_dir, exist_ok=True)
        recognizer.save(os.path.join(model_dir, "face_recognizer.yml"))
        print("Training completed.")
    else:
        print("No face images found. Please capture faces first.")

if __name__ == "__main__":
    train_model()

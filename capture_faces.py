import cv2
import os

def capture_faces():
    name = input("Enter your name: ")

    # Get the base directory where this script is located
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "..", "data", "faces")
    path = os.path.join(data_dir, name)

    os.makedirs(path, exist_ok=True)
    print(f"Saving images to: {path}")  # ✅ Debug line

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame from webcam.")
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        if len(faces) == 0:
            print("No face detected.")

        for (x, y, w, h) in faces:
            count += 1
            face = gray[y:y+h, x:x+w]
            file_path = os.path.join(path, f"img{count}.jpg")
            cv2.imwrite(file_path, face)
            print(f"Saved image {file_path}")
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        cv2.imshow("Capturing Faces", frame)
        if cv2.waitKey(1) & 0xFF == ord('q') or count >= 50:
            print("Finished capturing faces.")
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    capture_faces()

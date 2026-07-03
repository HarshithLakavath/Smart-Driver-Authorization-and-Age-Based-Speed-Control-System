import cv2
import numpy as np
import os
import time
from collections import deque

# Load face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_alt2.xml'
)

# Load and train face recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

faces_path = r"C:\Users\DELL\Desktop\smartdrive_faces\authorized"

print("Loading your face data...")
faces = []
labels = []

for img_file in os.listdir(faces_path):
    if img_file.endswith(".jpg"):
        img_path = os.path.join(faces_path, img_file)
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        img = cv2.resize(img, (200, 200))
        faces.append(img)
        labels.append(1)

recognizer.train(faces, np.array(labels))
print(f"Trained on {len(faces)} face photos!")
print("Starting engine control system...")

cam = cv2.VideoCapture(0)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

engine_status = "LOCKED"
no_face_timer = None
LOCK_DELAY = 5
stable_faces = []
face_buffer = deque(maxlen=10)

CONFIDENCE_THRESHOLD = 80  # lower = stricter

while True:
    ret, frame = cam.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)

    detected = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=4, minSize=(60, 60)
    )

    authorized = False

    for (x, y, w, h) in detected:
        face_roi = gray[y:y+h, x:x+w]
        face_roi = cv2.resize(face_roi, (200, 200))

        label, confidence = recognizer.predict(face_roi)

        if confidence < CONFIDENCE_THRESHOLD:
            # Authorized driver
            authorized = True
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 3)
            cv2.putText(frame, f"HARSHITH ✓ ({int(confidence)})",
                        (x, y-10), cv2.FONT_HERSHEY_SIMPLEX,
                        0.7, (0, 255, 0), 2)
        else:
            # Unauthorized driver
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 3)
            cv2.putText(frame, f"UNAUTHORIZED! ({int(confidence)})",
                        (x, y-10), cv2.FONT_HERSHEY_SIMPLEX,
                        0.7, (0, 0, 255), 2)

    face_buffer.append(authorized)
    auth_present = sum(face_buffer) >= 3

    if auth_present:
        no_face_timer = None
        engine_status = "RUNNING"
    else:
        if no_face_timer is None:
            no_face_timer = time.time()

        elapsed = time.time() - no_face_timer

        if elapsed >= LOCK_DELAY:
            engine_status = "LOCKED"
        else:
            remaining = int(LOCK_DELAY - elapsed)
            cv2.putText(frame, f"Locking in {remaining}s...",
                        (20, 90), cv2.FONT_HERSHEY_SIMPLEX,
                        0.8, (0, 165, 255), 2)

    # Header
    cv2.rectangle(frame, (0, 0), (640, 55), (0, 0, 0), -1)
    cv2.putText(frame, "Smart Driver Authorization System",
                (10, 20), cv2.FONT_HERSHEY_SIMPLEX,
                0.55, (255, 255, 0), 1)

    if engine_status == "RUNNING":
        cv2.putText(frame, "ENGINE: RUNNING",
                    (10, 45), cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "ENGINE: LOCKED",
                    (10, 45), cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (0, 0, 255), 2)

    cv2.imshow("Smart Driver Authorization System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
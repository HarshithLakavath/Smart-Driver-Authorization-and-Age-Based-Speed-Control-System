import cv2
import time
from collections import deque

# Load both front AND side face detectors
front_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_alt2.xml'
)
profile_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_profileface.xml'
)

cam = cv2.VideoCapture(0)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

engine_status = "LOCKED"
no_face_timer = None
LOCK_DELAY = 5
stable_faces = []
face_buffer = deque(maxlen=12)

print("SmartDrive Sentinel v2.4 - Running...")
print("Press Q to quit")

while True:
    ret, frame = cam.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)

    # Detect front faces
    front_faces = front_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=4, minSize=(60, 60)
    )

    # Detect left profile
    profile_left = profile_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=4, minSize=(60, 60)
    )

    # Detect right profile (flip image)
    flipped = cv2.flip(gray, 1)
    profile_right = profile_cascade.detectMultiScale(
        flipped, scaleFactor=1.1, minNeighbors=4, minSize=(60, 60)
    )

    # Combine all detections
    all_faces = []
    if len(front_faces) > 0:
        all_faces.extend(front_faces)
    if len(profile_left) > 0:
        all_faces.extend(profile_left)
    if len(profile_right) > 0:
        all_faces.extend(profile_right)

    # Keep only largest face
    if len(all_faces) > 1:
        all_faces = sorted(all_faces, key=lambda f: f[2]*f[3], reverse=True)[:1]

    face_buffer.append(len(all_faces) > 0)
    face_present = sum(face_buffer) >= 3

    if face_present:
        no_face_timer = None
        engine_status = "RUNNING"

        if len(all_faces) > 0:
            stable_faces = all_faces
            for (x, y, w, h) in all_faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 3)
                cv2.putText(frame, "DRIVER DETECTED", (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        else:
            for (x, y, w, h) in stable_faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 3)
                cv2.putText(frame, "DRIVER DETECTED", (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    else:
        if no_face_timer is None:
            no_face_timer = time.time()

        elapsed = time.time() - no_face_timer

        if elapsed >= LOCK_DELAY:
            engine_status = "LOCKED"
            stable_faces = []
        else:
            remaining = int(LOCK_DELAY - elapsed)
            cv2.putText(frame, f"DRIVER MISSING! Locking in {remaining}s",
                        (20, 80), cv2.FONT_HERSHEY_SIMPLEX,
                        0.8, (0, 165, 255), 2)

    cv2.rectangle(frame, (0, 0), (640, 50), (0, 0, 0), -1)
    cv2.putText(frame, "SmartDrive Sentinel v2.4",
                (10, 20), cv2.FONT_HERSHEY_SIMPLEX,
                0.55, (255, 255, 0), 1)

    if engine_status == "RUNNING":
        cv2.putText(frame, "ENGINE: RUNNING",
                    (10, 42), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "ENGINE: LOCKED",
                    (10, 42), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 0, 255), 2)

    cv2.imshow("SmartDrive Sentinel", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
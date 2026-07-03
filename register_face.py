import cv2
import os

# Folder to save your face
save_path = r"C:\Users\DELL\Desktop\smartdrive_faces\authorized"

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_alt2.xml'
)

cam = cv2.VideoCapture(0)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

count = 0
total = 30  # captures 30 photos of your face

print("FACE REGISTRATION — Smart Driver System")
print("Look at camera. Moving your head slightly helps.")
print("Capturing 30 photos...")

while count < total:
    ret, frame = cam.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)

    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(80, 80)
    )

    for (x, y, w, h) in faces:
        count += 1
        face_img = gray[y:y+h, x:x+w]
        face_img = cv2.resize(face_img, (200, 200))
        filename = os.path.join(save_path, f"face_{count}.jpg")
        cv2.imwrite(filename, face_img)

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, f"Capturing {count}/{total}",
                    (x, y-10), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 255, 0), 2)

    cv2.putText(frame, "FACE REGISTRATION MODE",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (255, 255, 0), 2)
    cv2.putText(frame, f"Photos: {count}/{total}",
                (10, 60), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0, 255, 0), 2)

    cv2.imshow("Register Face", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()

if count >= total:
    print(f"SUCCESS! {count} face photos saved!")
    print("Now run: python smartdrive_v3.py")
else:
    print(f"Only {count} photos captured. Run again!")

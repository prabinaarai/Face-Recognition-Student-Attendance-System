import cv2
import os

def generate_admin_dataset(admin_id=1):
    # Folder to save admin face data
    dataset_path = "admin_data"
    if not os.path.exists(dataset_path):
        os.makedirs(dataset_path)

    # Haarcascade for face detection
    face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

    def face_cropped(img):
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_classifier.detectMultiScale(gray, 1.3, 5)
        if len(faces) == 0:
            return None
        for (x, y, w, h) in faces:
            return img[y:y+h, x:x+w]

    cap = cv2.VideoCapture(0)
    img_id = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        face = face_cropped(frame)
        if face is not None:
            img_id += 1
            face = cv2.resize(face, (450, 450))
            face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

            # Save image to dataset folder
            file_name_path = os.path.join(dataset_path, f"admin.{admin_id}.{img_id}.jpg")
            cv2.imwrite(file_name_path, face)

            cv2.putText(frame, f"Capturing Image {img_id}", (50, 50), cv2.FONT_HERSHEY_COMPLEX, 1, (0,255,0), 2)
            cv2.imshow("Admin Dataset", frame)

        # Stop after capturing 100 images or press Enter
        if cv2.waitKey(1) == 13 or img_id == 100:
            break

    cap.release() 
    cv2.destroyAllWindows()
    print("Admin dataset collection completed.")

if __name__ == "__main__":
    generate_admin_dataset(admin_id=1)

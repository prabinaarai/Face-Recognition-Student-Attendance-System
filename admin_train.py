import cv2
import os
import numpy as np
from PIL import Image
from tkinter import messagebox

def train_admin():
    dataset_path = "admin_data"
    model_path = "admin_classifier.xml"

    if not os.path.exists(dataset_path) or len(os.listdir(dataset_path)) == 0:
        print("No admin dataset found. Please run admin_dataset.py first.")
        return

    faces = []
    ids = []

    for file in os.listdir(dataset_path):
        if file.endswith(".jpg"):
            path = os.path.join(dataset_path, file)
            img = Image.open(path).convert('L')  # Convert to grayscale
            image_np = np.array(img, 'uint8')
            id_ = int(file.split('.')[1])  # Extract admin_id from filename
            faces.append(image_np)
            ids.append(id_)

    ids = np.array(ids)

    # Train the LBPH face recognizer
    clf = cv2.face.LBPHFaceRecognizer_create()
    clf.train(faces, ids)
    clf.write(model_path)

    print("Admin training completed. Model saved as admin_classifier.xml")

if __name__ == "__main__":
    train_admin()

import cv2
import numpy as np
import os
from PIL import Image
from tkinter import messagebox
import tkinter as tk

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x500+200+100")
        self.root.title("Train Dataset")

        # Title label
        title_lbl = tk.Label(self.root, text="TRAIN FACE DATASET",
                             font=("times new roman", 30, "bold"), fg="green")
        title_lbl.pack(pady=20)

        # Train button
        train_btn = tk.Button(self.root, text="START TRAINING",
                              font=("times new roman", 15, "bold"),
                              bg="purple", fg="white", cursor="hand2",
                              command=self.train_classifier)
        train_btn.pack(pady=40)

    def train_classifier(self):
        data_dir = "data"   # Folder containing student face images
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", "No dataset folder found!", parent=self.root)
            return

        # Collect image paths
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir) if file.endswith(".jpg")]

        if len(path) == 0:
            messagebox.showerror("Error", "No student images found in dataset!", parent=self.root)
            return

        faces = []
        ids = []

        for image in path:
            # Convert each image to grayscale
            img = Image.open(image).convert('L')
            imageNp = np.array(img, 'uint8')

            # Extract ID from filename: format user.<id>.<sample>.jpg
            try:
                id = int(os.path.split(image)[1].split('.')[1])
            except:
                continue  # Skip files that don’t match the format

            faces.append(imageNp)
            ids.append(id)

        ids = np.array(ids)

        # Create and train the recognizer
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("Classifier.xml")

        messagebox.showinfo("Result", "Training completed successfully!\nClassifier.xml has been updated.", parent=self.root)


if __name__ == "__main__":
    root = tk.Tk()
    obj = Train(root)
    root.mainloop()

import cv2
import os
import numpy as np
from tkinter import messagebox
import mysql.connector

class AdminLogin:
    def __init__(self, root, on_success):
        """
        root: Tkinter root window
        on_success: callback function to open main system after login
        """
        self.root = root
        self.on_success = on_success
        self.face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        self.admin_model_path = "admin_classifier.xml"

    def face_cropped(self, img):
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = self.face_classifier.detectMultiScale(gray, 1.3, 5)
        if len(faces) == 0:
            return None
        for (x, y, w, h) in faces:
            return img[y:y+h, x:x+w]

    def login(self):
        try:
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.read(self.admin_model_path)
        except:
            messagebox.showerror("Error", "Admin model not found. Please train admin dataset first.", parent=self.root)
            return

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            messagebox.showerror("Camera Error", "Cannot access webcam.", parent=self.root)
            return

        recognized = False
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            face = self.face_cropped(frame)
            if face is not None:
                face = cv2.resize(face, (450, 450))
                face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                id_, predict = clf.predict(face)
                confidence = int((100 * (1 - predict / 300)))
                if confidence > 75:
                    recognized = True
                    cv2.putText(frame, "Admin Recognized", (50, 50), cv2.FONT_HERSHEY_COMPLEX, 1, (0,255,0), 2)
                    cv2.imshow("Admin Login", frame)
                    cv2.waitKey(1000)
                    break
                else:
                    cv2.putText(frame, "Unknown", (50,50), cv2.FONT_HERSHEY_COMPLEX, 1, (0,0,255),2)
            cv2.imshow("Admin Login", frame)
            if cv2.waitKey(1) == 13:  # Enter to exit manually
                break

        cap.release()
        cv2.destroyAllWindows()

        if recognized:
            messagebox.showinfo("Success", "Admin login successful!", parent=self.root)
            self.on_success()
        else:
            messagebox.showerror("Failed", "Admin login failed.", parent=self.root)

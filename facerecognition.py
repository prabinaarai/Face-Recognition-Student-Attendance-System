import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
import mysql.connector
import csv
from datetime import datetime

class Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1500x800+0+0")
        self.root.title("Face Recognition System")

        title_lbl = tk.Label(self.root, text="FACE RECOGNITION", font=("times new roman",35,"bold"), fg="purple")
        title_lbl.place(x=0, y=0, width=1500, height=45)

        # Background Images
        img_top = Image.open(r"D:\face_recognition_system\images1\f5.jpg").resize((650,700), Image.Resampling.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl1 = tk.Label(self.root, image=self.photoimg_top)
        f_lbl1.place(x=0, y=55, width=650, height=700)

        img_bottom = Image.open(r"D:\face_recognition_system\images1\f2.jpg").resize((950,700), Image.Resampling.LANCZOS)
        self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)
        f_lbl2 = tk.Label(self.root, image=self.photoimg_bottom)
        f_lbl2.place(x=650, y=55, width=950, height=700)

        # Face Recognition Button
        btn = tk.Button(f_lbl2, text="FACE RECOGNITION", cursor="hand2", command=self.recognition,
                        font=("times new roman", 13, "bold"), bg="purple", fg="white")
        btn.place(x=365, y=620, width=210, height=40)

    # Attendance marking
    def mark_attendance(self, i, n, r, d):
        file_path = "attendance.csv"
        now = datetime.now()
        current_date = now.strftime("%d/%m/%Y")
        already_marked = False

        try:
            with open(file_path, "r", newline='') as f:
                csv_reader = csv.reader(f)
                next(csv_reader, None)
                for row in csv_reader:
                    if len(row) > 5 and row[0] == i and row[5] == current_date:
                        already_marked = True
                        break
        except FileNotFoundError:
            pass

        if not already_marked:
            with open(file_path, "a+", newline='') as f:
                f.seek(0)
                if not f.read(1):
                    csv.writer(f).writerow(["ID", "Name", "Roll", "Department", "Time", "Date", "Status"])
                csv.writer(f).writerow([i, n, r, d, now.strftime("%H:%M:%S"), current_date, "Present"])
                print(f"Attendance marked for {n} (ID: {i})")
        else:
            print(f"Attendance for {n} (ID: {i}) already marked today.")

    # Recognition
    def recognition(self):
        try:
            face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.read("Classifier.xml")
        except cv2.error:
            messagebox.showerror("File Error", "Could not load 'haarcascade_frontalface_default.xml' or 'Classifier.xml'", parent=self.root)
            return

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            messagebox.showerror("Camera Error", "Could not open webcam.", parent=self.root)
            return

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=10)

            for (x, y, w, h) in faces:
                id, predict = clf.predict(gray[y:y+h, x:x+w])
                confidence = int(100 * (1 - predict/300))

                try:
                    conn = mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb")
                    cursor = conn.cursor()
                    cursor.execute("SELECT Name, roll, dep FROM student WHERE ID=%s", (str(id),))
                    result = cursor.fetchone()
                    conn.close()

                    if result and confidence > 77:
                        n, r, d = result
                        cv2.putText(frame, f"ID: {id}", (x, y-75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)
                        cv2.putText(frame, f"Name: {n}", (x, y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)
                        cv2.putText(frame, f"Roll: {r}", (x, y-30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)
                        cv2.putText(frame, f"Dept: {d}", (x, y-5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)
                        self.mark_attendance(str(id), n, r, d)
                    else:
                        cv2.putText(frame, "Unknown Face", (x, y-5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)
                        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,0,255), 3)

                except mysql.connector.Error as e:
                    messagebox.showerror("Database Error", str(e), parent=self.root)
                    return

                cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 3)

            cv2.imshow("Face Recognition (Press ENTER to exit)", frame)

            if cv2.waitKey(1) == 13:  # Enter key to exit
                break

        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    root = tk.Tk()
    obj = Recognition(root)
    root.mainloop()

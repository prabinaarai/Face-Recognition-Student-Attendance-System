import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import bcrypt
import re
import os
from student import Student
from train import Train
from facerecognition import Recognition
from attendance import Attendance
import csv
from tkinter import filedialog, messagebox
from admin_login import AdminLogin
import datetime  # Add this import for the datetime module

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1500x800+0+0")
        self.root.title("Face Recognition System")

        # first img
        img = Image.open(r"D:\face_recognition_system\images1\a3.jpg")
        img = img.resize((500,130), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = tk.Label(self.root,image=self.photoimg)
        f_lbl.place(x=0, y=0, width=500, height=130)

        # second img
        img1 = Image.open(r"D:\face_recognition_system\images1\f1.jpg")
        img1 = img1.resize((500,130), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = tk.Label(self.root,image=self.photoimg1)
        f_lbl.place(x=500, y=0, width=500, height=130)

        # third img
        img2 = Image.open(r"D:\face_recognition_system\images1\a1.jpg")
        img2 = img2.resize((500,130), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl = tk.Label(self.root,image=self.photoimg2)
        f_lbl.place(x=1000, y=0, width=500, height=130)

        # background
        img3 = Image.open(r"D:\face_recognition_system\images1\a2.jpg")
        img3 = img3.resize((1500,750), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = tk.Label(self.root, image = self.photoimg3)
        bg_img.place(x=0, y=130,width=1500,height=690)

        title_lbl = tk.Label(bg_img, text="ATTENDANCE SYSTEM WITH FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="Purple")
        title_lbl.place(x=0,y=0,width=1500,height=45)

        # student button
        img4 = Image.open(r"D:\face_recognition_system\images1\f11.jpg")
        img4 = img4.resize((220,220), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1 = tk.Button(bg_img, image=self.photoimg4,command=self.student_details,cursor="hand2")
        b1.place(x=200, y=100,width=220,height=220)

        b1_1 = tk.Button(bg_img, text="Student Details",command=self.student_details,cursor="hand2", font=("times new roman",15, "bold"),fg="white", bg="Purple")
        b1_1.place(x=200, y=300,width=220,height=40)

        # detect face button
        img5 = Image.open(r"D:\face_recognition_system\images1\f5.jpg")
        img5 = img5.resize((220,220), Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b1 = tk.Button(bg_img, image=self.photoimg5,cursor="hand2",command=self.face_data)
        b1.place(x=600, y=100,width=220,height=220)

        b1_1 = tk.Button(bg_img, text="Face Detector",cursor="hand2",command=self.face_data, font=("times new roman",15, "bold"),fg="white", bg="Purple")
        b1_1.place(x=600, y=300,width=220,height=40)

        # attendence face button
        img6 = Image.open(r"D:\face_recognition_system\images1\f8.jpg")
        img6 = img6.resize((220,220), Image.Resampling.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b1 = tk.Button(bg_img, image=self.photoimg6,cursor="hand2",command=self.attendance_data)
        b1.place(x=1000, y=100,width=220,height=220)

        b1_1 = tk.Button(bg_img, text="Attendence",cursor="hand2",command=self.attendance_data, font=("times new roman",15, "bold"),fg="white", bg="Purple")
        b1_1.place(x=1000, y=300,width=220,height=40)

        # help face button
        # img7 = Image.open(r"D:\face_recognition_system\images1\f6.jpg")
        # img7 = img7.resize((220,220), Image.Resampling.LANCZOS)
        # self.photoimg7 = ImageTk.PhotoImage(img7)

        # b1 = tk.Button(bg_img, image=self.photoimg7,cursor="hand2")
        # b1.place(x=1100, y=100,width=220,height=220)

        # b1_1 = tk.Button(bg_img, text="Help Desk",cursor="hand2", font=("times new roman",15, "bold"),fg="white", bg="Purple")
        # b1_1.place(x=1100, y=300,width=220,height=40)

        # train face button
        img8 = Image.open(r"D:\face_recognition_system\images1\f2.jpg")
        img8 = img8.resize((220,220), Image.Resampling.LANCZOS)
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b1 = tk.Button(bg_img, image=self.photoimg8,cursor="hand2",command=self.train_data)
        b1.place(x=200, y=380,width=220,height=220)

        b1_1 = tk.Button(bg_img, text="Train Data",cursor="hand2",command=self.train_data, font=("times new roman",15, "bold"),fg="white", bg="Purple")
        b1_1.place(x=200, y=580,width=220,height=40)

        # Photos face button
        img9 = Image.open(r"D:\face_recognition_system\images1\f9.jpg")
        img9 = img9.resize((220,220), Image.Resampling.LANCZOS)
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b1 = tk.Button(bg_img, image=self.photoimg9,cursor="hand2",command=self.open_img)
        b1.place(x=600, y=380,width=220,height=220)

        b1_1 = tk.Button(bg_img, text="Photos",cursor="hand2",command=self.open_img, font=("times new roman",15, "bold"),fg="white", bg="Purple")
        b1_1.place(x=600, y=580,width=220,height=40)

        # Developer face button
        # img10 = Image.open(r"D:\face_recognition_system\images1\f12.jpeg")
        # img10 = img10.resize((220,220), Image.Resampling.LANCZOS)
        # self.photoimg10 = ImageTk.PhotoImage(img10)

        # b1 = tk.Button(bg_img, image=self.photoimg10,cursor="hand2")
        # b1.place(x=800, y=380,width=220,height=220)

        # b1_1 = tk.Button(bg_img, text="Developer",cursor="hand2", font=("times new roman",15, "bold"),fg="white", bg="Purple")
        # b1_1.place(x=800, y=580,width=220,height=40)

        # exit face button
        img11 = Image.open(r"D:\face_recognition_system\images1\f13.jpg")
        img11 = img11.resize((220,220), Image.Resampling.LANCZOS)
        self.photoimg11 = ImageTk.PhotoImage(img11)

        b1 = tk.Button(bg_img, image=self.photoimg11,cursor="hand2", command=self.exit_app)
        b1.place(x=1000, y=380,width=220,height=220)

        b1_1 = tk.Button(bg_img, text="Exit",cursor="hand2", command=self.exit_app, font=("times new roman",15, "bold"),fg="white", bg="Purple")
        b1_1.place(x=1000, y=580,width=220,height=40)

     #    # Button for admin login
     #    btn_admin = tk.Button(self.root, text="Admin Login", command=self.admin_login, font=("times new roman", 13, "bold"), bg="purple", fg="white")
     #    btn_admin.place(x=1300, y=10, width=150, height=40)

     #    # Button to download attendance CSV
     #    btn_download = tk.Button(self.root, text="Download Attendance", command=self.download_attendance, font=("times new roman", 13, "bold"), bg="purple", fg="white")
     #    btn_download.place(x=1100, y=10, width=180, height=40)


    def open_img(self):
        os.startfile("data")

    # ============function buttons============
    def student_details(self):
        self.new_window = tk.Toplevel(self.root)
        self.app = Student(self.new_window)

    def train_data(self):
        self.new_window = tk.Toplevel(self.root)
        self.app = Train(self.new_window)

    def face_data(self):
        self.new_window = tk.Toplevel(self.root)
        self.app = Recognition(self.new_window)

    def attendance_data(self):
        self.new_window = tk.Toplevel(self.root)
        self.app = Attendance(self.new_window)

    def exit_app(self):
        self.exit = messagebox.askyesno("Face Recognition","Are you sure you want to exit this project?", parent=self.root)
        if self.exit > 0:
            self.root.destroy()
        else:
            return

#     def admin_login(self):
#         def open_system():
#             messagebox.showinfo("Access Granted", "You can now access all features.", parent=self.root)
#         admin = AdminLogin(self.root, open_system)
#         admin.login()

#     def download_attendance(self):
#         try:
#             today = datetime.datetime.now().strftime("%Y-%m-%d")
#             file_name = f"attendance/attendance_{today}.csv"
#             if not os.path.exists(file_name):
#                 messagebox.showerror("Error", "No attendance file found for today.", parent=self.root)
#                 return
#             save_path = filedialog.asksaveasfilename(defaultextension=".csv", initialfile=f"attendance_{today}.csv")
#             if save_path:
#                 with open(file_name, "r") as src, open(save_path, "w", newline="") as dest:
#                     dest.write(src.read())
#                     messagebox.showinfo("Success", f"Attendance saved to {save_path}", parent=self.root)
#         except Exception as e:
#             messagebox.showerror("Error", f"Error saving attendance: {str(e)}", parent=self.root)


if __name__ == "__main__":
    root = tk.Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
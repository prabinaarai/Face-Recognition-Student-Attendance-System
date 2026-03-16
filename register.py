import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import bcrypt 
import re

class Register:
    def __init__(self, root):
        self.root = root
        self.root.title("Register")
        self.root.geometry("1550x800+0+0")

        # ======variables===========
        self.var_fname = tk.StringVar()
        self.var_lname = tk.StringVar()
        self.var_contact = tk.StringVar()
        self.var_email = tk.StringVar()
        self.var_securityQ = tk.StringVar()
        self.var_securityA = tk.StringVar()
        self.var_pass = tk.StringVar()
        self.var_confpass = tk.StringVar()

        # === Background Image ===
        ### BEST PRACTICE: Open with Image.open first
        img_bg = Image.open(r"D:\face_recognition_system\images\bgr.jpg")
        self.bg = ImageTk.PhotoImage(img_bg)
        lbl_bg = tk.Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        # === Left Image ===
        img_left = Image.open(r"D:\face_recognition_system\images\left.jpg")
        self.bg1 = ImageTk.PhotoImage(img_left)
        left_lbl = tk.Label(self.root, image=self.bg1)
        left_lbl.place(x=50, y=100, width=470, height=550)

        # === Main Frame ===
        frame = tk.Frame(self.root, bg="white")
        frame.place(x=520, y=100, width=800, height=550)

        ### CORRECTION 2: Used tk.Label instead of tk.Frame for the title
        register_lbl = tk.Label(frame, text="REGISTER HERE", font=("times new roman", 20, "bold"), fg="darkgreen", bg="white")
        register_lbl.place(x=20, y=20) # Adjusted placement to be inside the frame

        # === Labels and Entry Fields ===

        # --- Row 1 ---
        fname = tk.Label(frame, text="First Name", font=("times new roman", 15, "bold"), bg="white")
        fname.place(x=50, y=100)

        ### CORRECTION 3: Removed invalid 'text' argument from Entry
        ### CORRECTION 1: Fixed typo 'palce' -> 'place'
        fname_entry = ttk.Entry(frame, textvariable=self.var_fname, font=("times new roman", 15, "bold"))
        fname_entry.place(x=50, y=130, width=250)

        l_name = tk.Label(frame, text="Last Name", font=("times new roman", 15, "bold"), bg="white", fg="black")
        l_name.place(x=370, y=100)

        self.txt_lname = ttk.Entry(frame, textvariable=self.var_lname, font=("times new roman", 15, "bold"))
        ### CORRECTION 1: Fixed typo 'palce' -> 'place'
        self.txt_lname.place(x=370, y=130, width=250)

        # --- Row 2 ---
        contact = tk.Label(frame, text="Contact No", font=("times new roman", 15, "bold"), bg="white", fg="black")
        contact.place(x=50, y=170)

        self.txt_contact = ttk.Entry(frame, textvariable=self.var_contact, font=("times new roman", 15, "bold"))
        ### CORRECTION 1: Fixed typo 'palce' -> 'place'
        ### CORRECTION 4: Corrected Y position to 200 to avoid overlapping
        self.txt_contact.place(x=50, y=200, width=250)

        email = tk.Label(frame, text="Email", font=("times new roman", 15, "bold"), bg="white", fg="black")
        email.place(x=370, y=170)

        self.txt_email = ttk.Entry(frame,textvariable=self.var_email, font=("times new roman", 15, "bold"))
        ### CORRECTION 1: Fixed typo 'palce' -> 'place'
        self.txt_email.place(x=370, y=200, width=250)

        # --- Row 3 ---
        security_Q = tk.Label(frame, text="Select Security Question", font=("times new roman", 15, "bold"), bg="white", fg="black")
        security_Q.place(x=50, y=240)

        ### CORRECTION 6: Fixed font typo 'romon' -> 'roman'
        ### CORRECTION 5: Changed 'value' to 'values'
        self.combo_security_Q = ttk.Combobox(frame, textvariable=self.var_securityQ, font=("times new roman", 15, "bold"), state="readonly")
        self.combo_security_Q["values"] = ("Select", "Your birth place", "Your bestfriend name", "Your favorite subject")
        self.combo_security_Q.place(x=50, y=270, width=250)
        self.combo_security_Q.current(0)

        security_A = tk.Label(frame, text="Security Answer", font=("times new roman", 15, "bold"), bg="white", fg="black")
        security_A.place(x=370, y=240)

        self.txt_security = ttk.Entry(frame,textvariable=self.var_securityA, font=("times new roman", 15, "bold"))
        ### CORRECTION 1: Fixed typo 'palce' -> 'place'
        self.txt_security.place(x=370, y=270, width=250)

        # --- Row 4 ---
        pswd = tk.Label(frame, text="Password", font=("times new roman", 15, "bold"), bg="white", fg="black")
        pswd.place(x=50, y=310)

        self.txt_pswd = ttk.Entry(frame, textvariable=self.var_pass, font=("times new roman", 15, "bold"))
        ### CORRECTION 1: Fixed typo 'palce' -> 'place'
        self.txt_pswd.place(x=50, y=340, width=250)

        confirm_pswd = tk.Label(frame, text="Confirm Password", font=("times new roman", 15, "bold"), bg="white", fg="black")
        confirm_pswd.place(x=370, y=310)

        self.txt_confirm_pswd = ttk.Entry(frame,textvariable=self.var_confpass, font=("times new roman", 15, "bold"))
        ### CORRECTION 1: Fixed typo 'palce' -> 'place'
        self.txt_confirm_pswd.place(x=370, y=340, width=250)

        # =====checkbox===========
        self.var_check = tk.IntVar()
        checkbtn = tk.Checkbutton(frame, text="I agree to the terms and conditions", variable=self.var_check, font=("times new roman", 12, "bold"), onvalue=1, offvalue=0)
        checkbtn.place(x=50, y=380)

        # ================button============
        img_register = Image.open(r"D:\face_recognition_system\images\b1.jpg")
        img_register = img_register.resize((200, 55), Image.Resampling.LANCZOS)
        self.photoimage_register = ImageTk.PhotoImage(img_register)
        ### CORRECTION 2: Used a unique variable name 'b1'
        b1 = tk.Button(frame, image=self.photoimage_register, command=self.register_data, borderwidth=0, cursor="hand2", bg="white")
        b1.place(x=10, y=420, width=200)

        img_login = Image.open(r"D:\face_recognition_system\images\b22.jpg")
        img_login = img_login.resize((200, 55), Image.Resampling.LANCZOS)
        self.photoimage_login = ImageTk.PhotoImage(img_login)
         ### CORRECTION 2: Used a unique variable name 'b2' for the second button
        b2 = tk.Button(frame, image=self.photoimage_login, borderwidth=0, cursor="hand2", bg="white")
        b2.place(x=330, y=420, width=200) 

        # =====function declaration============

    # (This is your register_data method)
    def register_data(self):
    # --- 1. VALIDATION ---
       email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    # This part is perfect! No changes needed here.
       if self.var_fname.get() == "" or self.var_email.get() == "" or self.var_securityQ.get() == "Select"  or self.var_contact.get()=="":
        messagebox.showerror("Error", "All fields are required")
       elif not re.match(email_pattern, self.var_email.get()):
        messagebox.showerror("Error", "Invalid email format. Please use a valid email (e.g., name@example.com)")
       elif not self.var_contact.get().isdigit():
        messagebox.showerror("Error", "Contact number must contain only digits")
       elif self.var_pass.get() != self.var_confpass.get():
        messagebox.showerror("Error", "Password and Confirm Password must be the same")
       elif self.var_check.get() == 0:
        messagebox.showerror("Error", "Please agree to our terms and conditions")
       else:
        # --- 2. DATABASE OPERATION (if validation passes) ---
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb")
            my_cursor = conn.cursor()

            # Check if user already exists
            query = ("SELECT * FROM register_data WHERE email=%s")
            value = (self.var_email.get(),)
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()

            if row is not None:
                messagebox.showerror("Error", "User already exists, please try another email")
            else:
                 password_bytes = self.var_pass.get().encode('utf-8')
                 hashed_pass = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
                
                 my_cursor.execute("INSERT INTO register_data VALUES (%s,%s,%s,%s,%s,%s,%s)", (
                    self.var_fname.get(),
                    self.var_lname.get(),
                    self.var_contact.get(),
                    self.var_email.get(),
                    self.var_securityQ.get(),
                    self.var_securityA.get(),
                    hashed_pass
                ))
                 messagebox.showinfo("Success", "Registered Successfully")

            conn.commit()
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"An error occurred: {str(es)}")
        


if __name__ == "__main__":
    root = tk.Tk() 
    app = Register(root)
    root.mainloop()
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import bcrypt
import re
import time
import datetime
from main import Face_Recognition_System



def main():
    win = tk.Tk()
    app=Login_Window(win)
    win.mainloop()


class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1550x800+0+0")

        # Background Image (This part was correct)
        img = Image.open(r"D:\face_recognition_system\images\bg1.jpg")
        self.bg = ImageTk.PhotoImage(img)
        lbl_bg = tk.Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        # Login Frame
        frame = tk.Frame(self.root, bg="black")
        frame.place(x=610, y=170, width=340, height=450)

        # Profile Icon
        
        img1 = Image.open(r"D:\face_recognition_system\images\user1.png")
        img1 = img1.resize((100, 100), Image.Resampling.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        
        lblimg1 = tk.Label(image=self.photoimage1, bg="black", borderwidth=0)
        lblimg1.place(x=730, y=175, width=100, height=100)

        # "Get Started" Text
        get_str = tk.Label(frame, text="Get Started", font=("times new roman", 20, "bold"), fg="white", bg="black")
        get_str.place(x=95, y=100)

        # Username
        username_lbl = tk.Label(frame, text="Username", font=("times new roman", 15, "bold"), fg="white", bg="black")
        username_lbl.place(x=70, y=155)

        ### CORRECTION 2: Use ttk.Entry, not ttk.tk.Entry
        self.txtuser = ttk.Entry(frame, font=("times new roman", 15))
        self.txtuser.place(x=40, y=180, width=270)

        # Password
        password_lbl = tk.Label(frame, text="Password", font=("times new roman", 15, "bold"), fg="white", bg="black")
        password_lbl.place(x=70, y=225)

       
        self.txtpass = ttk.Entry(frame, font=("times new roman", 15), show='*')
        self.txtpass.place(x=40, y=250, width=270)

        # ========= Icon Images within the Frame ===========
        
        # User Icon
        img2 = Image.open(r"D:\face_recognition_system\images\user1.png")
        img2 = img2.resize((25, 25), Image.Resampling.LANCZOS)
       
        self.photoimage2 = ImageTk.PhotoImage(img2)
       
        icon_user = tk.Label(frame, image=self.photoimage2, bg="black", borderwidth=0)
        icon_user.place(x=40, y=152, width=25, height=25) # Positioned next to "Username"

        # Password Icon
        img3 = Image.open(r"D:\face_recognition_system\images\lock2.jpg")
        img3 = img3.resize((25, 25), Image.Resampling.LANCZOS)
       
        self.photoimage3 = ImageTk.PhotoImage(img3)
       
        icon_pass = tk.Label(frame, image=self.photoimage3, bg="black", borderwidth=0)
        icon_pass.place(x=40, y=222, width=25, height=25) # Positioned next to "Password"
        
        # ======== Buttons ==============

        
        loginbtn = tk.Button(frame, command=self.login, text="Login", font=("times new roman", 15, "bold"), bd=3, relief=tk.RIDGE, fg="white", bg="darkblue", activeforeground="white", activebackground="darkblue")
        loginbtn.place(x=110, y=300, width=120, height=35)

        # Register Button
       
        registerbtn = tk.Button(frame, text="New User Register",command=self.register_window, font=("times new roman", 10, "bold"), borderwidth=0, fg="white", bg="black", activeforeground="white", activebackground="black")
        registerbtn.place(x=15, y=350, width=160)

        # Forget Password Button
       
        forgetbtn = tk.Button(frame, text="Forgot Password",command=self.forgot_password_window, font=("times new roman", 10, "bold"), borderwidth=0, fg="white", bg="black", activeforeground="white", activebackground="black")
        forgetbtn.place(x=10, y=380, width=160) # Adjusted y to not overlap with register

    def register_window(self):
        self.new_window=tk.Toplevel(self.root)
        self.app=Register(self.new_window)  

     # The login function is a method of the class
    def login(self):
        if self.txtuser.get() == "" or self.txtpass.get() == "":
            messagebox.showerror("Error", "All fields are required")
            return
        conn = None
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb")
            my_cursor = conn.cursor()
            query = "SELECT pass FROM register_data WHERE email=%s"
            value = (self.txtuser.get(),)
            my_cursor.execute(query, value)

            row = my_cursor.fetchone()
            if row is None:
                # Optionally, allow hardcoded super admin fallback if not in DB
                if self.txtuser.get() == "prabina" and self.txtpass.get() == "123":
                    messagebox.showinfo("Success", "Login successful. Welcome, super Admin!")
                    self.new_window = tk.Toplevel(self.root)
                    self.app = Face_Recognition_System(self.new_window)
                else:
                    messagebox.showerror("Error", "Invalid Username & Password")
            else:
                stored_hashed_password = row[0]
                entered_password_bytes = self.txtpass.get().encode('utf-8')
                if isinstance(stored_hashed_password, str):
                    stored_hashed_password = stored_hashed_password.encode('utf-8')
                if bcrypt.checkpw(entered_password_bytes, stored_hashed_password):
                    messagebox.showinfo("Success", "Login successful. Welcome!")
                    self.new_window = tk.Toplevel(self.root)
                    self.app = Face_Recognition_System(self.new_window)
                else:
                    messagebox.showerror("Error", "Invalid Username or Password")

        except Exception as es:
         messagebox.showerror("Error", f"A database error occurred: {str(es)}")
    
        finally:
        # This 'finally' block ensures the connection is closed even if an error occurs
         if conn is not None and conn.is_connected():
            ### Unnecessary conn.commit() is removed ###
            conn.close()

            # ========reset password=========
    def reset_pass(self):
        if self.combo_security_Q.get() == "Select":
         messagebox.showerror("Error", "You must select a security question.", parent=self.root2)
         return
        elif self.txt_security.get() == "":
         messagebox.showerror("Error", "Please enter the security answer.", parent=self.root2)
         return
        elif self.txt_newpass.get() == "":
         messagebox.showerror("Error", "Please enter the new password.", parent=self.root2)
         return
    # Assuming self.txtuser.get() is available from the forgot password window's email field
        elif self.txtuser.get() == "":
         messagebox.showerror("Error", "Email field cannot be empty.", parent=self.root2)
         return
        conn = None
        try:
             conn = mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb")
             my_cursor = conn.cursor()
        
        # FIX #1: Correct query to validate email, question, AND answer
             query = "SELECT * FROM register_data WHERE email=%s AND securityQ=%s AND securityA=%s"
             value = (
                self.txtuser.get(),
                self.combo_security_Q.get(),
                self.txt_security.get()  # FIX #2: Used .get()
        )
             my_cursor.execute(query, value)
             row = my_cursor.fetchone()
             if row is None:
              messagebox.showerror("Error", "The security question or answer is incorrect. Please try again.", parent=self.root2)
             else:
            # The user is validated, now update the password SECURELY
            
            # FIX #3: HASH THE NEW PASSWORD
              new_password_bytes = self.txt_newpass.get().encode('utf-8')
              hashed_new_pass = bcrypt.hashpw(new_password_bytes, bcrypt.gensalt())
            
              update_query = "UPDATE register_data SET pass=%s WHERE email=%s"
              update_value = (hashed_new_pass, self.txtuser.get())
              my_cursor.execute(update_query, update_value)

              conn.commit()
              messagebox.showinfo("Success", "Your password has been reset successfully. You can now log in with your new password.", parent=self.root2)
    
        except Exception as es:
         messagebox.showerror("Database Error", f"An error occurred: {str(es)}", parent=self.root2)

        finally:
        # FIX #4: Ensure the connection is always closed
         if conn is not None and conn.is_connected():
            conn.close()
            # self.root2.destroy()
           
           

    
            # ==========forgot passwor======

    def forgot_password_window(self):
       if self.txtuser.get()=="":
          messagebox.showerror("Error", "Please enter the email address to reset password")
       else:
          conn = mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb")
          my_cursor = conn.cursor()
          query = "SELECT * FROM register_data WHERE email=%s"
          value = (self.txtuser.get(),) # <-- Use the correct variable name
          my_cursor.execute(query, value)
          row=my_cursor.fetchone()
          if row is None:
               messagebox.showerror("Error","Please enter the valid user name")
          else:
             conn.close()
             self.root2=tk.Toplevel()
             self.root2.title("Foget Password")
             self.root2.geometry("340x450+610+170")

             l=tk.Label(self.root2,text="Forgot Password", font=("times new roman",20,"bold"),fg="red",bg="white")
             l.place(x=0, y=10, relwidth=1)

             security_Q = tk.Label(self.root2, text="Select Security Question", font=("times new roman", 15, "bold"), bg="white", fg="black")
             security_Q.place(x=50, y=80)

         
             self.combo_security_Q = ttk.Combobox(self.root2, font=("times new roman", 15, "bold"), state="readonly")
             self.combo_security_Q["values"] = ("Select", "Your birth place", "Your bestfriend name", "Your favorite subject")
             self.combo_security_Q.place(x=50, y=110, width=250)
             self.combo_security_Q.current(0)

             security_A = tk.Label(self.root2, text="Security Answer", font=("times new roman", 15, "bold"), bg="white", fg="black")
             security_A.place(x=50, y=150)

             self.txt_security = ttk.Entry(self.root2, font=("times new roman", 15, "bold"))
            ### CORRECTION 1: Fixed typo 'palce' -> 'place'
             self.txt_security.place(x=50, y=180, width=250)


             new_password = tk.Label(self.root2, text="New Password", font=("times new roman", 15, "bold"), bg="white", fg="black")
             new_password.place(x=50, y=220)

             self.txt_newpass = ttk.Entry(self.root2, font=("times new roman", 15, "bold"), show='*')
             self.txt_newpass.place(x=50, y=250, width=250)

             btn = tk.Button(self.root2,text="Reset", font=("times new roman",15,"bold"), fg="white", bg="green",command=self.reset_pass)
             btn.place(x=130,y=290)


          
          

            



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

        self.txt_pswd = ttk.Entry(frame, textvariable=self.var_pass, font=("times new roman", 15, "bold"), show='*')
        self.txt_pswd.place(x=50, y=340, width=250)

        confirm_pswd = tk.Label(frame, text="Confirm Password", font=("times new roman", 15, "bold"), bg="white", fg="black")
        confirm_pswd.place(x=370, y=310)

        self.txt_confirm_pswd = ttk.Entry(frame,textvariable=self.var_confpass, font=("times new roman", 15, "bold"), show='*')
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
        b2 = tk.Button(frame, image=self.photoimage_login, command=self.return_login, borderwidth=0, cursor="hand2", bg="white")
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
            ### CORRECTION 1: All database logic is now correctly indented inside the 'try' block.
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
                # (This is where you would HASH the password before inserting)
                 password_bytes = self.var_pass.get().encode('utf-8')
                 hashed_pass = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
                
                 my_cursor.execute("INSERT INTO register_data VALUES (%s,%s,%s,%s,%s,%s,%s)", (
                    self.var_fname.get(),
                    self.var_lname.get(),
                    self.var_contact.get(),
                    self.var_email.get(),
                    self.var_securityQ.get(),
                    self.var_securityA.get(),
                    hashed_pass   # In a real app, this should be the hashed password
                ))
                
              
                ### It will only show after a successful insertion.
                 messagebox.showinfo("Success", "Registered Successfully")

            conn.commit()
            conn.close()

        except Exception as es:
            messagebox.showerror("Error", f"An error occurred: {str(es)}")

    def return_login(self):
       self.root.destroy()
        
       


if __name__ == "__main__":
   main()
    
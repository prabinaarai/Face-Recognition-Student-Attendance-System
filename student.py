import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
import cv2
import os
import re
from datetime import datetime

class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1500x800+0+0")
        self.root.title("Face Recognition System")

        # ====================variables================
        self.var_ID = tk.StringVar()
        self.display_id = tk.StringVar()
        self.var_Name = tk.StringVar()
        self.var_email = tk.StringVar()
        self.var_roll = tk.StringVar()
        self.var_address = tk.StringVar()
        self.var_phone = tk.StringVar()
        self.var_gender = tk.StringVar()
        self.var_dep = tk.StringVar()
        self.var_course = tk.StringVar()
        self.var_div = tk.StringVar()
        self.var_DOB = tk.StringVar()
        self.var_Year = tk.StringVar()
        self.var_Sem = tk.StringVar()
        self.var_supervisor = tk.StringVar()
        self.var_radio1 = tk.StringVar(value="No")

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

        title_lbl = tk.Label(bg_img, text="STUDENT MANAGEMENT SYSTEM",font=("times new roman",35,"bold"),bg="purple",fg="white")
        title_lbl.place(x=0,y=0,width=1500,height=45)

        main_frame = tk.Frame(bg_img, bd=2)
        main_frame.place(x=10, y=50, width=1410, height=600)

        # leftside frame
        Left_frame = tk.LabelFrame(main_frame, bd=2, bg="white",relief=tk.RIDGE,text="Student details", font=("times new roman",12,"bold"))
        Left_frame.place(x=10, y=10, width=710, height=580)

        img_left = Image.open(r"D:\face_recognition_system\images\bg.jpg")
        img_left = img_left.resize((700,130), Image.Resampling.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)
        f_lbl = tk.Label(Left_frame,image=self.photoimg_left)
        f_lbl.place(x=5, y=0, width=700, height=130)

        # current course
        current_course_frame = tk.LabelFrame(Left_frame, bd=2, bg="white",relief=tk.RIDGE,text="Current cousre Informations", font=("times new roman",12,"bold"))
        current_course_frame.place(x=5, y=135, width=700, height=125)

        # department
        dep_label=tk.Label(current_course_frame,text="Department",font=("times new roman",13,"bold"),bg="white")
        dep_label.grid(row=0,column=0,padx=10,sticky="w")
        dep_combo = ttk.Combobox(current_course_frame,textvariable=self.var_dep, font=("times new roman", 13, "bold"),width=17,state="readonly")
        dep_combo["values"]=("Select Department","IT","BBA","BSW","BBS")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=2,pady=10, sticky="w")

        # course
        course_label=tk.Label(current_course_frame,text="Course",font=("times new roman",13,"bold"),bg="white")
        course_label.grid(row=0,column=2,padx=10,sticky="w")
        course_combo = ttk.Combobox(current_course_frame,textvariable=self.var_course, font=("times new roman", 13, "bold"),width=20,state="readonly")
        course_combo["values"]=("Select Course","BCA","BBA","CSIT","BSW","BBS","BIM")
        course_combo.current(0)
        course_combo.grid(row=0,column=3,padx=2,pady=10,sticky="w")

        # year
        year_label=tk.Label(current_course_frame,text="Year",font=("times new roman",13,"bold"),bg="white")
        year_label.grid(row=1,column=0,padx=10,sticky="w")
        year_combo = ttk.Combobox(current_course_frame,textvariable=self.var_Year, font=("times new roman", 13, "bold"),width=17,state="readonly")
        year_combo["values"]=("Select Year","2020-2021","2021-2022","2022-2024","2024-2026")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=2,pady=10, sticky="w")

        # semester
        Semester_label=tk.Label(current_course_frame,text="Semester",font=("times new roman",13,"bold"),bg="white")
        Semester_label.grid(row=1,column=2,padx=10,sticky="w")
        Semester_combo = ttk.Combobox(current_course_frame,textvariable=self.var_Sem, font=("times new roman", 13, "bold"),width=17,state="readonly")
        Semester_combo["values"]=("Select Semester","Sem-1","Sem-2","Sem-3","Sem-4","sem-8")
        Semester_combo.current(0)
        Semester_combo.grid(row=1,column=3,padx=2,pady=10, sticky="w")

        # class student info
        class_student_frame = tk.LabelFrame(Left_frame, bd=2, bg="white",relief=tk.RIDGE,text="Class student Informations", font=("times new roman",12,"bold"))
        class_student_frame.place(x=5, y=250, width=700, height=300)

        # student ID (readonly)
        studentId_label=tk.Label(class_student_frame,text="StudentID:",font=("times new roman",13,"bold"),bg="white")
        studentId_label.grid(row=0,column=0,padx=10,pady=5,sticky="w")
        studentId_entry = ttk.Entry(class_student_frame,textvariable=self.display_id,width=19,font=("times new roman", 13,"bold"), state="readonly")
        studentId_entry.grid(row=0,column=1,padx=10,pady=5,sticky="w")

        # student name
        studentName_label=tk.Label(class_student_frame,text="Student Name:",font=("times new roman",13,"bold"),bg="white")
        studentName_label.grid(row=0,column=2,padx=10,pady=5,sticky="w")
        studentName_entry = ttk.Entry(class_student_frame,textvariable=self.var_Name,width=19,font=("times new roman", 13,"bold"))
        studentName_entry.grid(row=0,column=3,padx=10,pady=5,sticky="w")

        # class division
        classDiv_label=tk.Label(class_student_frame,text="Class Division:",font=("times new roman",13,"bold"),bg="white")
        classDiv_label.grid(row=1,column=0,padx=10,pady=5,sticky="w")
        classDiV_combo = ttk.Combobox(class_student_frame,textvariable=self.var_div, font=("times new roman", 13, "bold"),width=17,state="readonly")
        classDiV_combo["values"]=("A","B","C")
        classDiV_combo.current(0)
        classDiV_combo.grid(row=1,column=1,padx=10,pady=5, sticky="w")

        # rollno
        studentRoll_label=tk.Label(class_student_frame,text="Roll No:",font=("times new roman",13,"bold"),bg="white")
        studentRoll_label.grid(row=1,column=2,padx=10,pady=5,sticky="w")
        studentRoll_entry = ttk.Entry(class_student_frame,textvariable=self.var_roll,width=19,font=("times new roman", 13,"bold"))
        studentRoll_entry.grid(row=1,column=3,padx=10,pady=5,sticky="w")

        # gender
        gender_label=tk.Label(class_student_frame,text="gender:",font=("times new roman",13,"bold"),bg="white")
        gender_label.grid(row=2,column=0,padx=10,pady=5,sticky="w")
        gender_combo = ttk.Combobox(class_student_frame,textvariable=self.var_gender, font=("times new roman", 13, "bold"),width=17,state="readonly")
        gender_combo["values"]=("Male","Female","Others")
        gender_combo.current(0)
        gender_combo.grid(row=2,column=1,padx=10,pady=5, sticky="w")

        # dob
        dob_label=tk.Label(class_student_frame,text="DOB (YYYY-MM-DD):",font=("times new roman",13,"bold"),bg="white")
        dob_label.grid(row=2,column=2,padx=10,pady=5,sticky="w")
        dob_entry = ttk.Entry(class_student_frame,textvariable=self.var_DOB,width=19,font=("times new roman", 13,"bold"))
        dob_entry.grid(row=2,column=3,padx=10,pady=5,sticky="w")

        # email
        email_label=tk.Label(class_student_frame,text="Email:",font=("times new roman",13,"bold"),bg="white")
        email_label.grid(row=3,column=0,padx=10,pady=5,sticky="w")
        email_entry = ttk.Entry(class_student_frame,textvariable=self.var_email,width=19,font=("times new roman", 13,"bold"))
        email_entry.grid(row=3,column=1,padx=10,pady=5,sticky="w")

        # phone no
        phone_label=tk.Label(class_student_frame,text="Phone No:",font=("times new roman",13,"bold"),bg="white")
        phone_label.grid(row=3,column=2,padx=10,pady=5,sticky="w")
        phone_entry = ttk.Entry(class_student_frame,textvariable=self.var_phone,width=19,font=("times new roman", 13,"bold"))
        phone_entry.grid(row=3,column=3,padx=10,pady=5,sticky="w")

        # Address
        address_label=tk.Label(class_student_frame,text="Address:",font=("times new roman",13,"bold"),bg="white")
        address_label.grid(row=4,column=0,padx=10,pady=5,sticky="w")
        address_entry = ttk.Entry(class_student_frame,textvariable=self.var_address,width=19,font=("times new roman", 13,"bold"))
        address_entry.grid(row=4,column=1,padx=10,pady=5,sticky="w")

        # supervisior name
        supervisor_label = tk.Label(class_student_frame, text="Supervisor Name:", font=("times new roman", 13, "bold"), bg="white")
        supervisor_label.grid(row=4, column=2, padx=10, pady=5, sticky="w")
        supervisor_combo = ttk.Combobox(class_student_frame, textvariable=self.var_supervisor, font=("times new roman", 13, "bold"), width=17, state="readonly")
        supervisor_combo["values"] = ("Select", "Dhiraj Sir", "Hemant Sir", "Nipun Sir")
        supervisor_combo.current(0)
        supervisor_combo.grid(row=4, column=3, padx=10, pady=5, sticky="w")


        # radio buttons
        radiobtn1 = ttk.Radiobutton(class_student_frame,variable=self.var_radio1, text="Take a photo sample",value="Yes")
        radiobtn1.grid(row=6,column=0)
        radiobtn2 = ttk.Radiobutton(class_student_frame,variable=self.var_radio1, text="No photo sample",value="No")
        radiobtn2.grid(row=6,column=1)

        # buttons frame
        btn_frame = tk.Frame(class_student_frame,bd=2,relief=tk.RIDGE, bg="white")
        btn_frame.place(x=0,y=200,width=695,height=30)
        save_btn = tk.Button(btn_frame, text="save",command=self.add_data,width=16, font=("times new roman", 13, "bold"),bg="purple", fg="white")
        save_btn.grid(row=0,column=0)
        update_btn = tk.Button(btn_frame, text="update", command=self.update_data,width=16, font=("times new roman", 13, "bold"),bg="purple", fg="white")
        update_btn.grid(row=0,column=1)
        delete_btn = tk.Button(btn_frame, text="delete", command=self.delete_data,width=16, font=("times new roman", 13, "bold"),bg="purple", fg="white")
        delete_btn.grid(row=0,column=2)
        reset_btn = tk.Button(btn_frame, text="reset", command=self.reset_data,width=17, font=("times new roman", 13, "bold"),bg="purple", fg="white")
        reset_btn.grid(row=0,column=3)

        # buttons frame1
        btn_frame1 = tk.Frame(class_student_frame,bd=2,relief=tk.RIDGE, bg="white")
        btn_frame1.place(x=0,y=235,width=695,height=30)
        photo_sample_btn = tk.Button(btn_frame1,command=self.generate_dataset, text="Take a photo sample",width=34, font=("times new roman", 13, "bold"),bg="purple", fg="white")
        photo_sample_btn.grid(row=0,column=0)
        update_photo_btn = tk.Button(btn_frame1, command=self.update_photo_sample, text="Update photo sample",width=34, font=("times new roman", 13, "bold"),bg="purple", fg="white")
        update_photo_btn.grid(row=0,column=1)

        # rightside frame
        Right_frame = tk.LabelFrame(main_frame, bd=2, bg="white",relief=tk.RIDGE,text="Student details", font=("times new roman",12,"bold"))
        Right_frame.place(x=730, y=10, width=665, height=580)

        img_right = Image.open(r"D:\face_recognition_system\images1\w1.jpg")
        img_right = img_right.resize((700,130), Image.Resampling.LANCZOS)
        self.photoimg_right = ImageTk.PhotoImage(img_right)
        f_lbl = tk.Label(Right_frame,image=self.photoimg_right)
        f_lbl.place(x=5, y=0, width=700, height=130)

        # ======search frame=======
        search_frame = tk.LabelFrame(Right_frame, bd=2, bg="white",relief=tk.RIDGE,text="Search System", font=("times new roman",12,"bold"))
        search_frame.place(x=5, y=130, width=655, height=70)

        search_label=tk.Label(search_frame,text="Search By:",font=("times new roman",13,"bold"),width=10,bg="purple",fg="white")
        search_label.grid(row=0,column=0,padx=10,pady=5,sticky="w")
        self.search_combo = ttk.Combobox(search_frame, font=("times new roman", 13, "bold"),width=12,state="readonly")
        self.search_combo["values"]=("Select ","ID","Name","Email","Roll.no")
        self.search_combo.current(0)
        self.search_combo.grid(row=0,column=1,padx=2,pady=10, sticky="w")
        self.search_entry = ttk.Entry(search_frame,width=13,font=("times new roman", 13,"bold"))
        self.search_entry.grid(row=0,column=2,padx=10,pady=5,sticky="w")
        search_btn = tk.Button(search_frame, text="Search",width=12, font=("times new roman", 12, "bold"),bg="purple", fg="white", command=self.search_data)
        search_btn.grid(row=0,column=3,padx=4)
        showall_btn = tk.Button(search_frame, text="ShowAll",width=12, command=self.fetch_data, font=("times new roman", 12, "bold"),bg="purple", fg="white")
        showall_btn.grid(row=0,column=4,padx=4)

        # ======table frame=======
        table_frame = tk.Frame(Right_frame, bd=2, bg="white",relief=tk.RIDGE)
        table_frame.place(x=5, y=210, width=655, height=345)

        # scrollbar
        scroll_x = ttk.Scrollbar(table_frame, orient="horizontal")
        scroll_y = ttk.Scrollbar(table_frame,orient="vertical")
        self.student_tbl = ttk.Treeview(table_frame,column=("ID","Name","email","roll","address","phone","gender","dep","course","div","DOB","Year","Sem","supervisor","photosample"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side= tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side = tk.RIGHT, fill=tk.Y)
        scroll_x.config(command=self.student_tbl.xview)
        scroll_y.config(command=self.student_tbl.yview)

        self.student_tbl.heading("ID",text="StudentID")
        self.student_tbl.heading("Name",text="Name")
        self.student_tbl.heading("email",text="Email")
        self.student_tbl.heading("roll",text="Roll.No")
        self.student_tbl.heading("address",text="Address")
        self.student_tbl.heading("phone",text="Phone")
        self.student_tbl.heading("gender",text="Gender")
        self.student_tbl.heading("dep",text="Department")
        self.student_tbl.heading("course",text="Course")
        self.student_tbl.heading("div",text="Division")
        self.student_tbl.heading("DOB",text="DOB")
        self.student_tbl.heading("Year",text="Year")
        self.student_tbl.heading("Sem",text="Semester")
        self.student_tbl.heading("supervisor",text="Supervisor")
        self.student_tbl.heading("photosample",text="PhotoSample")
        self.student_tbl["show"]="headings"

        self.student_tbl.column("ID",width=100)
        self.student_tbl.column("Name",width=100)
        self.student_tbl.column("email",width=100)
        self.student_tbl.column("roll",width=100)
        self.student_tbl.column("address",width=100)
        self.student_tbl.column("phone",width=100)
        self.student_tbl.column("gender",width=100)
        self.student_tbl.column("dep",width=100)
        self.student_tbl.column("course",width=100)
        self.student_tbl.column("div",width=100)
        self.student_tbl.column("DOB",width=100)
        self.student_tbl.column("Year",width=100)
        self.student_tbl.column("Sem",width=100)
        self.student_tbl.column("supervisor",width=100)
        self.student_tbl.column("photosample",width=100)

        self.student_tbl.pack(fill=tk.BOTH,expand=1)
        self.student_tbl.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()
        self.set_new_display_id()


    def get_next_numeric_id(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT ID FROM student ORDER BY CAST(ID AS UNSIGNED) DESC LIMIT 1")
            last = my_cursor.fetchone()
            conn.close()
            if last and str(last[0]).isdigit():
                return int(last[0]) + 1
            else:
                try:
                    if last:
                        digits = ''.join(filter(str.isdigit, str(last[0])))
                        return int(digits) + 1 if digits else 1
                except:
                    return 1
        except Exception as e:
            return 1

    def format_display_id(self, numeric_id):
        return f"STU{int(numeric_id):03d}"

    def set_new_display_id(self):
        next_id = self.get_next_numeric_id()
        self.var_ID.set(str(next_id))
        self.display_id.set(self.format_display_id(next_id))

    def validate_email(self, email):
        regex = r'^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'
        if not re.fullmatch(regex, email):
            messagebox.showerror("Validation Error", "Invalid email format. Please use 'name@domain.com'.", parent=self.root)
            return False
        return True

    def validate_dob(self, dob):
        try:
            datetime.strptime(dob, '%Y-%m-%d')
            return True
        except ValueError:
            messagebox.showerror("Validation Error", "Invalid Date of Birth format. Please use 'YYYY-MM-DD'.", parent=self.root)
            return False

    def validate_phone(self, phone):
        if not phone.isdigit() or len(phone) != 10:
            messagebox.showerror("Validation Error", "Invalid phone number. It must be a 10-digit number.", parent=self.root)
            return False
        return True
    
    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_Name.get()=="" or self.var_email.get()=="" or self.var_phone.get()=="" or self.var_DOB.get()=="":
            messagebox.showerror("Error", "Required fields: Department, Name, Email, DOB, Phone.",parent=self.root)
            return

        if not self.validate_email(self.var_email.get()):
            return
        if not self.validate_dob(self.var_DOB.get()):
            return
        if not self.validate_phone(self.var_phone.get()):
            return

        try:
            if not self.var_ID.get():
                self.set_new_display_id()

            numeric_id = self.var_ID.get()
            conn = mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb")
            my_cursor = conn.cursor()

            my_cursor.execute("SELECT ID FROM student WHERE ID=%s", (numeric_id,))
            if my_cursor.fetchone():
                messagebox.showerror("Error", f"Student with ID {numeric_id} already exists. Try Update instead.", parent=self.root)
                conn.close()
                return

            my_cursor.execute("INSERT INTO student (ID, Name, email, roll, address, phone, gender, dep, course, `div`, DOB, `Year`, Sem, supervisor, photosample) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                        numeric_id,
                                                                                                        self.var_Name.get(),
                                                                                                        self.var_email.get(),
                                                                                                        self.var_roll.get(),
                                                                                                        self.var_address.get(),
                                                                                                        self.var_phone.get(),
                                                                                                        self.var_gender.get(),
                                                                                                        self.var_dep.get(),
                                                                                                        self.var_course.get(),
                                                                                                        self.var_div.get(),
                                                                                                        self.var_DOB.get(),
                                                                                                        self.var_Year.get(),
                                                                                                        self.var_Sem.get(),
                                                                                                        self.var_supervisor.get(),
                                                                                                        self.var_radio1.get()
                                                                                                    ))
            conn.commit()
            conn.close()
            self.fetch_data()
            messagebox.showinfo("SUCCESS","Student details added successfully", parent=self.root)

            self.reset_data()
            self.set_new_display_id()
        except Exception as es:
            messagebox.showerror("error",f"Due to:({str(es)})",parent=self.root)

    def fetch_data(self):
        conn = None
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb")
            my_cursor = conn.cursor()
            my_cursor.execute("select * from student")
            data = my_cursor.fetchall()

            if len(data) != 0:
               self.student_tbl.delete(*self.student_tbl.get_children())
               for row in data:
                self.student_tbl.insert("",'end',values=row)
        except Exception as e:
                messagebox.showerror("Database Error", f"An error occurred: {str(e)}", parent=self.root)
        finally:
                if conn is not None and conn.is_connected():
                    conn.close()

    def search_data(self):
        qtype = self.search_combo.get()
        q = self.search_entry.get().strip()
        if qtype == "Select " or not q:
            messagebox.showwarning("Input needed", "Please select a search type and enter a query.", parent=self.root)
            return
        mapping = {"ID":"ID","Name":"Name","Email":"email","Roll.no":"roll"}
        col = mapping.get(qtype)
        if not col:
            messagebox.showerror("Error", "Invalid search type", parent=self.root)
            return
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb")
            my_cursor = conn.cursor()
            sql = f"SELECT * FROM student WHERE {col} LIKE %s"
            my_cursor.execute(sql, (f"%{q}%",))
            rows = my_cursor.fetchall()
            conn.close()
            self.fetchDataToTable(rows)
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred: {str(e)}", parent=self.root)

    def fetchDataToTable(self, rows):
        self.student_tbl.delete(*self.student_tbl.get_children())
        for r in rows:
            self.student_tbl.insert("", "end", values=r)

    def get_cursor(self, event=""):
        cursor_focus = self.student_tbl.focus()
        if not cursor_focus:
            return
        content = self.student_tbl.item(cursor_focus)
        data = content["values"]

        self.var_ID.set(str(data[0]))
        try:
            self.display_id.set(self.format_display_id(int(data[0])))
        except:
            self.display_id.set(str(data[0]))
        self.var_Name.set(data[1])
        self.var_email.set(data[2])
        self.var_roll.set(data[3])
        self.var_address.set(data[4])
        self.var_phone.set(data[5])
        self.var_gender.set(data[6])
        self.var_dep.set(data[7])
        self.var_course.set(data[8])
        self.var_div.set(data[9])
        self.var_DOB.set(data[10])
        self.var_Year.set(data[11])
        self.var_Sem.set(data[12])
        self.var_supervisor.set(data[13])
        self.var_radio1.set(data[14])

    def update_data(self):
        if self.var_dep.get() == "Select Department" or self.var_Name.get() == "" or self.var_ID.get() == "":
            messagebox.showerror("Error", "All required fields must be filled.", parent=self.root)
            return

        if not self.validate_email(self.var_email.get()):
            return
        if not self.validate_dob(self.var_DOB.get()):
            return
        if not self.validate_phone(self.var_phone.get()):
            return

        is_confirmed = messagebox.askyesno("Update Confirmation", "Are you sure you want to update this student's data?", parent=self.root)

        if not is_confirmed:
            return

        try:
            student_id_to_update = self.var_ID.get()
            with mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb") as conn:
                with conn.cursor() as my_cursor:
                    sql_query = """UPDATE student SET Name=%s, email=%s, roll=%s, address=%s, phone=%s,
                                                   gender=%s, dep=%s, course=%s, `div`=%s, DOB=%s,
                                                   `Year`=%s, Sem=%s, supervisor=%s, photosample=%s
                                             WHERE ID=%s"""

                    values = (
                        self.var_Name.get(), self.var_email.get(), self.var_roll.get(),
                        self.var_address.get(), self.var_phone.get(), self.var_gender.get(),
                        self.var_dep.get(), self.var_course.get(), self.var_div.get(),
                        self.var_DOB.get(), self.var_Year.get(), self.var_Sem.get(),
                        self.var_supervisor.get(), self.var_radio1.get(),
                        student_id_to_update
                    )

                    my_cursor.execute(sql_query, values)

                    if my_cursor.rowcount == 0:
                        messagebox.showwarning("Warning", f"No student found with ID '{student_id_to_update}'.\nData was not updated.", parent=self.root)
                    else:
                        conn.commit()
                        messagebox.showinfo("Success", "Student data updated successfully.", parent=self.root)

            self.fetch_data()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"An unexpected error occurred: {str(es)}", parent=self.root)

    def delete_data(self):
        if self.var_ID.get()=="":
            messagebox.showerror("Error","Student id must be required",parent=self.root)
        else:
            try:
                delete = messagebox.askyesno("Delete", "Are you sure you want to delete this student's data?", parent=self.root)
                if delete:
                    conn = mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb")
                    my_cursor = conn.cursor()
                    sql = "DELETE FROM student WHERE ID=%s"
                    val = (self.var_ID.get(),)
                    my_cursor.execute(sql,val)
                    conn.commit()
                    conn.close()
                else:
                    return
                self.fetch_data()
                messagebox.showinfo("Delete","Successfully deleted",parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"An unexpected error occurred: {str(es)}", parent=self.root)

    def reset_data(self):
        self.var_ID.set("")
        self.display_id.set("")
        self.var_Name.set("")
        self.var_email.set("")
        self.var_roll.set("")
        self.var_address.set("")
        self.var_phone.set("")
        self.var_gender.set("Male")
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_div.set("A")
        self.var_DOB.set("")
        self.var_Year.set("Select Year")
        self.var_Sem.set("Select Semester")
        self.var_supervisor.set("Select")
        self.var_radio1.set("No")
        self.set_new_display_id()

    # ===========data set or take a photo
    def generate_dataset(self):
        if self.var_dep.get() == "Select Department" or self.var_Name.get() == "" or self.var_email.get()=="" or self.var_phone.get()=="" or self.var_DOB.get()=="" or self.var_supervisor.get() == "Select":
            messagebox.showerror("Error", "Required fields: Department, Name, Email, DOB, Phone, and Supervisor.", parent=self.root)
            return

        if not self.validate_email(self.var_email.get()):
            return
        if not self.validate_dob(self.var_DOB.get()):
            return
        if not self.validate_phone(self.var_phone.get()):
            return

        if not self.var_ID.get():
            self.set_new_display_id()

        student_id = self.var_ID.get()
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="root@123", database="mydb")
            my_cursor = conn.cursor()
            update_query = """UPDATE student SET Name=%s, email=%s, roll=%s, address=%s, phone=%s,
                                                   gender=%s, dep=%s, course=%s, `div`=%s, DOB=%s,
                                                   `Year`=%s, Sem=%s, supervisor=%s, photosample=%s
                                             WHERE ID=%s"""
            values = (
                self.var_Name.get(), self.var_email.get(), self.var_roll.get(),
                self.var_address.get(), self.var_phone.get(), self.var_gender.get(),
                self.var_dep.get(), self.var_course.get(), self.var_div.get(),
                self.var_DOB.get(), self.var_Year.get(), self.var_Sem.get(),
                self.var_supervisor.get(), self.var_radio1.get(),
                student_id
            )
            my_cursor.execute(update_query, values)
            if my_cursor.rowcount == 0:
                insert_query = "INSERT INTO student (ID, Name, email, roll, address, phone, gender, dep, course, `div`, DOB, `Year`, Sem, supervisor, photosample) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
                my_cursor.execute(insert_query, (student_id, self.var_Name.get(), self.var_email.get(), self.var_roll.get(),
                                                 self.var_address.get(), self.var_phone.get(), self.var_gender.get(),
                                                 self.var_dep.get(), self.var_course.get(), self.var_div.get(),
                                                 self.var_DOB.get(), self.var_Year.get(), self.var_Sem.get(),
                                                 self.var_supervisor.get(), self.var_radio1.get()))
            conn.commit()
            conn.close()
            self.fetch_data()
            self.reset_data()
            messagebox.showinfo("Next Step", f"Database updated for student ID: {student_id}.\nNow preparing to capture face.", parent=self.root)

            # Start face capture
            self.capture_faces(student_id)

        except Exception as es:
            messagebox.showerror("Error", f"An unexpected error occurred: {str(es)}", parent=self.root)
    
    #  Update existing photo sample
    def update_photo_sample(self):
        # Check if a student is selected
        if self.var_ID.get() == "":
            messagebox.showerror("Error", "Please select a student from the table to update their photo sample.", parent=self.root)
            return

        # Confirmation message
        confirm = messagebox.askyesno("Confirm Update", "Are you sure you want to delete the existing photos and capture new ones for this student?", parent=self.root)
        if not confirm:
            return
            
        student_id = self.var_ID.get()
        try:
            # Delete old photos
            path = "data"
            for file_name in os.listdir(path):
                if file_name.startswith(f"user.{student_id}."):
                    os.remove(os.path.join(path, file_name))
            
            # Start new capture session
            messagebox.showinfo("Success", "Existing photos have been deleted. Now capturing new photos.", parent=self.root)
            self.capture_faces(student_id)

        except Exception as es:
            messagebox.showerror("Error", f"An unexpected error occurred: {str(es)}", parent=self.root)

    def capture_faces(self, student_id):
        # Face capture logic, separated for reuse
        face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        def face_cropped(img):
            gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            faces = face_classifier.detectMultiScale(gray,1.3,5)
            if len(faces) == 0:
                return None
            for(x,y,w,h) in faces:
                face_cropped_img = img[y:y+h,x:x+w]
                return face_cropped_img

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            messagebox.showerror("Error", "Could not open webcam.", parent=self.root)
            return

        img_id = 0
        if not os.path.exists("data"):
            os.makedirs("data")

        while True:
            ret, my_frame = cap.read()
            if not ret:
                break
            cropped_face_img = face_cropped(my_frame)

            if cropped_face_img is not None:
                img_id += 1
                face = cv2.resize(cropped_face_img, (450, 450))
                face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                file_name = f"data/user.{student_id}.{img_id}.jpg"
                cv2.imwrite(file_name, face)
                cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                cv2.imshow("Capture face....", face)

            if cv2.waitKey(1) == 13 or int(img_id) >= 100:
                break

        cap.release()
        cv2.destroyAllWindows()
        messagebox.showinfo("Result","Generating data sets successfully")
        self.set_new_display_id()


if __name__ == "__main__":
    root = tk.Tk()
    obj = Student(root)
    root.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import os
import csv

class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.title("Attendance Management System")
        self.root.geometry("1366x768+0+0")

        # ========= Variables =========
        self.var_attendance_id = tk.StringVar()
        self.var_attendance_roll = tk.StringVar()
        self.var_attendance_name = tk.StringVar()
        self.var_attendance_dep = tk.StringVar()
        self.var_attendance_time = tk.StringVar()
        self.var_attendance_date = tk.StringVar()
        self.var_attendance_attendance = tk.StringVar()
        self.mydata = []

        # ========= Background Image =========
        self.original_bg = Image.open("images/bg.jpg")
        self.bg_img = ImageTk.PhotoImage(self.original_bg)
        self.bg_lbl = tk.Label(self.root, image=self.bg_img)
        self.bg_lbl.place(x=0, y=0, relwidth=1, relheight=1)
        self.root.bind("<Configure>", self.resize_bg)

        # ========= Top Banner =========
        top_img = Image.open(r"D:\face_recognition_system\images1\a3.jpg")
        top_img = top_img.resize((1366, 150), Image.LANCZOS)
        self.top_photo = ImageTk.PhotoImage(top_img)
        top_lbl = tk.Label(self.root, image=self.top_photo)
        top_lbl.place(x=0, y=0, width=1366, height=150)

        # ========= Title =========
        title_lbl = tk.Label(self.root, text="ATTENDANCE MANAGEMENT SYSTEM",
                             font=("times new roman", 30, "bold"),
                             bg="purple", fg="white")
        title_lbl.place(x=0, y=150, width=1366, height=50)

        # ========= Main Frame =========
        main_frame = tk.Frame(self.root, bd=2, bg="white")
        main_frame.place(x=10, y=210, width=1340, height=540)

        # ========= Left Frame (Form) =========
        Left_frame = tk.LabelFrame(main_frame, bd=2, relief=tk.RIDGE,
                                   text="Student Attendance Details",
                                   font=("times new roman", 12, "bold"), bg="white")
        Left_frame.place(x=10, y=10, width=650, height=520)

        tk.Label(Left_frame, text="AttendanceID:", font=("times new roman", 13, "bold"), bg="white").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        ttk.Entry(Left_frame, textvariable=self.var_attendance_id, width=20, font=("times new roman", 13, "bold")).grid(row=0, column=1, padx=10, pady=5, sticky="w")

        tk.Label(Left_frame, text="Roll:", font=("times new roman", 13, "bold"), bg="white").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        ttk.Entry(Left_frame, textvariable=self.var_attendance_roll, width=20, font=("times new roman", 13, "bold")).grid(row=1, column=1, padx=10, pady=5, sticky="w")

        tk.Label(Left_frame, text="Name:", font=("times new roman", 13, "bold"), bg="white").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        ttk.Entry(Left_frame, textvariable=self.var_attendance_name, width=20, font=("times new roman", 13, "bold")).grid(row=2, column=1, padx=10, pady=5, sticky="w")

        tk.Label(Left_frame, text="Department:", font=("times new roman", 13, "bold"), bg="white").grid(row=3, column=0, padx=10, pady=5, sticky="w")
        ttk.Entry(Left_frame, textvariable=self.var_attendance_dep, width=20, font=("times new roman", 13, "bold")).grid(row=3, column=1, padx=10, pady=5, sticky="w")

        tk.Label(Left_frame, text="Time:", font=("times new roman", 13, "bold"), bg="white").grid(row=4, column=0, padx=10, pady=5, sticky="w")
        ttk.Entry(Left_frame, textvariable=self.var_attendance_time, width=20, font=("times new roman", 13, "bold")).grid(row=4, column=1, padx=10, pady=5, sticky="w")

        tk.Label(Left_frame, text="Date:", font=("times new roman", 13, "bold"), bg="white").grid(row=5, column=0, padx=10, pady=5, sticky="w")
        ttk.Entry(Left_frame, textvariable=self.var_attendance_date, width=20, font=("times new roman", 13, "bold")).grid(row=5, column=1, padx=10, pady=5, sticky="w")

        tk.Label(Left_frame, text="Attendance Status:", font=("times new roman", 13, "bold"), bg="white").grid(row=6, column=0, padx=10, pady=5, sticky="w")
        self.combo_status = ttk.Combobox(Left_frame, textvariable=self.var_attendance_attendance, font=("times new roman", 13, "bold"), state="readonly", width=18)
        self.combo_status["values"] = ("Present", "Absent")
        self.combo_status.current(0)
        self.combo_status.grid(row=6, column=1, padx=10, pady=5, sticky="w")

        # Buttons Frame
        btn_frame = tk.Frame(Left_frame, bd=2, relief=tk.RIDGE, bg="white")
        btn_frame.place(x=10, y=300, width=620, height=120)

        tk.Button(btn_frame, text="Import CSV", command=self.import_csv, width=14, font=("times new roman", 13, "bold"), bg="blue", fg="white").grid(row=0, column=0, padx=40, pady=10 )
        tk.Button(btn_frame, text="Export CSV", command=self.export_csv, width=14, font=("times new roman", 13, "bold"), bg="blue", fg="white").grid(row=3, column=0, padx=40, pady=10)
        tk.Button(btn_frame, text="Update", command=self.update_data, width=14, font=("times new roman", 13, "bold"), bg="green", fg="white").grid(row=0, column=4, padx=140, pady=10)
        tk.Button(btn_frame, text="Reset", command=self.reset_data, width=14, font=("times new roman", 13, "bold"), bg="orange", fg="white").grid(row=3, column=4, padx=140, pady=10)

        # ========= Right Frame (Table) =========
        Right_frame = tk.LabelFrame(main_frame, bd=2, relief=tk.RIDGE, text="Attendance Details", font=("times new roman", 12, "bold"), bg="white")
        Right_frame.place(x=670, y=10, width=650, height=520)

        scroll_x = ttk.Scrollbar(Right_frame, orient=tk.HORIZONTAL)
        scroll_y = ttk.Scrollbar(Right_frame, orient=tk.VERTICAL)

        self.AttendanceReportTable = ttk.Treeview(Right_frame, columns=("id","roll","name","dep","time","date","status"),
                                                 xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("id", text="AttendanceID")
        self.AttendanceReportTable.heading("roll", text="Roll")
        self.AttendanceReportTable.heading("name", text="Name")
        self.AttendanceReportTable.heading("dep", text="Department")
        self.AttendanceReportTable.heading("time", text="Time")
        self.AttendanceReportTable.heading("date", text="Date")
        self.AttendanceReportTable.heading("status", text="Status")
        self.AttendanceReportTable["show"] = "headings"

        for col in ("id","roll","name","dep","time","date","status"):
            self.AttendanceReportTable.column(col, width=100)

        self.AttendanceReportTable.pack(fill=tk.BOTH, expand=1)
        self.AttendanceReportTable.bind("<ButtonRelease>", self.get_cursor)

        # ========= Auto CSV Load - Correct Placement =========
        # This call must happen AFTER the table (self.AttendanceReportTable) has been created.
        self.auto_load_csv(r"D:\face_recognition_system\attendance.csv")

    # ========= Functions (resize, csv, etc.) =========
    def resize_bg(self, event):
        new_width = event.width
        new_height = event.height
        resized = self.original_bg.resize((new_width, new_height), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(resized)
        self.bg_lbl.config(image=self.bg_img)
        self.bg_lbl.image = self.bg_img

    def fetchData(self, rows):
        self.mydata = rows
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for row in rows:
            self.AttendanceReportTable.insert("", tk.END, values=row)

    def import_csv(self):
        filename = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV",
                                              filetypes=(("CSV File","*.csv"),("All File","*.*")), parent=self.root)
        if filename:
            with open(filename) as myfile:
                csvread = csv.reader(myfile, delimiter=",")
                next(csvread)  # skip header
                rows = list(csvread)
            self.fetchData(rows)

    def export_csv(self):
        if not self.mydata:
            messagebox.showerror("No Data", "No Data found to export", parent=self.root)
            return
        filename = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Save CSV",
                                                filetypes=(("CSV File","*.csv"),("All File","*.*")), parent=self.root)
        if filename:
            with open(filename, mode="w", newline="") as myfile:
                exp_write = csv.writer(myfile, delimiter=",")
                exp_write.writerow(["AttendanceID","Roll","Name","Department","Time","Date","Status"])
                for row in self.mydata:
                    exp_write.writerow(row)
            messagebox.showinfo("Data Export", "Your data has been exported to " + os.path.basename(filename))

    def get_cursor(self, event=""):
        cursor_row = self.AttendanceReportTable.focus()
        if not cursor_row:
            return
        content = self.AttendanceReportTable.item(cursor_row)
        rows = content.get('values', [])
        if rows:
            self.var_attendance_id.set(rows[0])
            self.var_attendance_roll.set(rows[1])
            self.var_attendance_name.set(rows[2])
            self.var_attendance_dep.set(rows[3])
            self.var_attendance_time.set(rows[4])
            self.var_attendance_date.set(rows[5])
            self.var_attendance_attendance.set(rows[6])

    def reset_data(self):
        self.var_attendance_id.set("")
        self.var_attendance_roll.set("")
        self.var_attendance_name.set("")
        self.var_attendance_dep.set("")
        self.var_attendance_time.set("")
        self.var_attendance_date.set("")
        self.var_attendance_attendance.set("")

    def update_data(self):
        selected = self.AttendanceReportTable.focus()
        if not selected:
            messagebox.showerror("Error", "Please select a record to update", parent=self.root)
            return
        updated_data = [self.var_attendance_id.get(), self.var_attendance_roll.get(),
                        self.var_attendance_name.get(), self.var_attendance_dep.get(),
                        self.var_attendance_time.get(), self.var_attendance_date.get(),
                        self.var_attendance_attendance.get()]
        self.AttendanceReportTable.item(selected, values=updated_data)
        for i, row in enumerate(self.mydata):
            if row[0] == updated_data[0]:
                self.mydata[i] = updated_data
                break
        messagebox.showinfo("Update", "Record updated successfully", parent=self.root)

    def auto_load_csv(self, path):
        """Automatically load CSV at start."""
        if os.path.exists(path):
            with open(path, newline='') as f:
                reader = csv.reader(f)
                self.mydata = list(reader)
            self.fetchData(self.mydata)

if __name__ == "__main__":
    root = tk.Tk()
    obj = Attendance(root)
    root.mainloop()
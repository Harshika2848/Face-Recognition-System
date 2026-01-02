from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from student import Student
from tkinter import messagebox
import mysql.connector
from time import strftime
from datetime import datetime
import numpy as np 
import cv2
import os
import csv
from tkinter import filedialog

mydata =[]
class Attendance:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        
        # /variable
        self.var_id = StringVar()
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_dep = StringVar()
        self.var_time = StringVar()
        self.var_date = StringVar()
        self.var_attendance= StringVar()
        # image 1
        img = Image.open("clg_image/attendnce-1.jpg")
        img = img.resize((800,200),Image.Resampling.LANCZOS)
        self.photoimg= ImageTk.PhotoImage(img)

        f_lbl = Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0, width=800 , height=200)
        
        
        # image 2
        img1 = Image.open("clg_image/Student-Attendance.webp")
        img1 = img1.resize((800,200),Image.Resampling.LANCZOS)
        self.photoimg1= ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root,image=self.photoimg1)
        f_lbl.place(x=800,y=0, width=800 , height=200)
        
        #  bg image
        img3 = Image.open("clg_image/blur.jpg")
        img3 = img3.resize((1540,700),Image.Resampling.LANCZOS)
        self.photoimg3= ImageTk.PhotoImage(img3)

        bg_img = Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=200, width=1540 , height=700)
        title_lbl = Label(bg_img, text="Attendance Management System",font=("times new roman",30,"bold"),bg="white", fg="darkgreen")
        title_lbl.place(x=0, y=-2, width=1540, height=50)
    # left frame
        main_frame = Frame(bg_img, bd=2 , bg="white")
        main_frame.place(x=20,y=55, width=1480 , height=592)
        Left_frame = LabelFrame(main_frame, bd=2,bg="white" ,relief=RIDGE, text="Student Attendance Details", font=("times new roman", 12 , "bold"))
        Left_frame.place(x=10,y=10,width=730,height=510)
        
        # image
        img_left = Image.open("clg_image/image.webp")
        img_left = img_left.resize((720,130),Image.Resampling.LANCZOS)
        self.photoimg_left= ImageTk.PhotoImage(img_left)
        f_lbl = Label(Left_frame,image=self.photoimg_left)
        f_lbl.place(x=5,y=0, width=720 , height=130)
        
        left_inside_frame = Frame(Left_frame, bd=2 ,relief=RIDGE, bg="white")
        left_inside_frame.place(x=3,y=135, width=720 , height=347)

         # attendance id
        Attendance_label = Label(left_inside_frame, bd=2,bg="white", text="AttendanceId:", font=("times new roman", 12 , "bold"))
        Attendance_label.grid(row=0 , column=0 ,padx=10 ,pady=5,sticky=W)
        Attendance_entry = ttk.Entry(left_inside_frame ,textvariable=self.var_id ,width=20 ,font=("times new roman", 12 , "bold"))
        Attendance_entry.grid(row=0,column=1,padx=10 ,pady=8,sticky=W)
         # roll id
        roll_label = Label(left_inside_frame, bd=2,bg="white", text="Roll:", font=("times new roman", 12 , "bold"))
        roll_label.grid(row=0 , column=2 ,padx=10 ,pady=5,sticky=W)
        roll_entry = ttk.Entry(left_inside_frame , width=20 ,textvariable=self.var_roll,font=("times new roman", 12 , "bold"))
        roll_entry.grid(row=0,column=3,padx=10 ,pady=8,sticky=W)
         # name id
        namelabel = Label(left_inside_frame, bd=2,bg="white", text="Name:", font=("times new roman", 12 , "bold"))
        namelabel.grid(row=1 , column=0 ,padx=10 ,pady=5,sticky=W)
        atten_entry = ttk.Entry(left_inside_frame , width=20 ,textvariable=self.var_name,font=("times new roman", 12 , "bold"))
        atten_entry.grid(row=1,column=1,padx=10 ,pady=8,sticky=W)
         # department id
        deplabel = Label(left_inside_frame, bd=2,bg="white", text="Department:", font=("times new roman", 12 , "bold"))
        deplabel.grid(row=1 , column=2 ,padx=10 ,pady=5,sticky=W)
        atten_entry= ttk.Entry(left_inside_frame , width=20 ,textvariable=self.var_dep,font=("times new roman", 12 , "bold"))
        atten_entry.grid(row=1,column=3,padx=10 ,pady=8,sticky=W)
         # time id
        time_label = Label(left_inside_frame, bd=2,bg="white", text="Time:", font=("times new roman", 12 , "bold"))
        time_label.grid(row=2 , column=0 ,padx=10 ,pady=5,sticky=W)
        atten_entry = ttk.Entry(left_inside_frame , width=20 ,textvariable=self.var_time,font=("times new roman", 12 , "bold"))
        atten_entry.grid(row=2,column=1,padx=10 ,pady=8,sticky=W)
         # date id
        date_label = Label(left_inside_frame, bd=2,bg="white", text="Date:", font=("times new roman", 12 , "bold"))
        date_label.grid(row=2 , column=2 ,padx=10 ,pady=5,sticky=W)
        date_entry = ttk.Entry(left_inside_frame , width=20 ,textvariable=self.var_date,font=("times new roman", 12 , "bold"))
        date_entry.grid(row=2,column=3,padx=10 ,pady=8,sticky=W)
        
        # attendance
        self_frame = Label(left_inside_frame, bd=2,bg="white", text="Attendance Status:", font=("times new roman", 12 , "bold"))
        self_frame.grid(row=3 , column=0 ,padx=10 ,pady=8,sticky=W)
        atten_combo = ttk.Combobox(
            left_inside_frame, font=("times new roman",12,"bold"), textvariable=self.var_attendance,
            width=18, state="readonly"
        )
        atten_combo["values"]=("Status","Present" ,"Absent")
        atten_combo.current(0)
        atten_combo.grid(row=3,column=1 ,padx=10 ,pady=8,sticky=W)
        # button frame
        btn_frame = Frame(left_inside_frame , bd=2 , relief=RIDGE , bg="white")
        btn_frame.place(x=0 , y=200 , width=715 , height=37)
        
        # import btn
        import_btn = Button(btn_frame , text="Import csv",command=self.importCsv,font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=18)
        import_btn.grid(row=0 , column=0)
        # export btn
        export_btn = Button(btn_frame , text="Export csv" , command=self.exportCsv,font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=19)
        export_btn.grid(row=0 , column=1)
        # update btn
        update_btn = Button(btn_frame , text="Update" , command=self.update_data,font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=19)
        update_btn.grid(row=0 , column=2)
        # reset btn
        reset_btn = Button(btn_frame ,text="Reset" ,command=self.reset_data, font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=19)
        reset_btn.grid(row=0 , column=3)
        
        
        
        
        
        
        
        
        
        
        
        # right frame
        Right_frame = LabelFrame(
            main_frame, bd=2, bg="white", relief=RIDGE,
            text="Attendance Details", font=("times new roman", 12, "bold")
        )
        Right_frame.place(x=750, y=10, width=720, height=510)
         # table frame
        table_frame = Frame(Right_frame, bd=2,bg="white" ,relief=RIDGE  )
        table_frame.place(x=2,y=5,width=710,height=480)
        scroll_x = ttk.Scrollbar(table_frame , orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame , orient=VERTICAL)
        self.AttendanceReportTable = ttk.Treeview(table_frame , columns=("id" ,"roll" ,"name" ,"Dep" , "time" , "date" ,"attendance") , xscrollcommand=scroll_x.set , yscrollcommand=scroll_y.set )
        scroll_x.pack(side = BOTTOM, fill=X)
        scroll_y.pack(side = RIGHT, fill=Y)
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)
        self.AttendanceReportTable.heading("id" , text="AttendanceId")
        self.AttendanceReportTable.heading("roll" , text="Roll")
        self.AttendanceReportTable.heading("name" , text="Name")
        self.AttendanceReportTable.heading("Dep" , text="Department")
        self.AttendanceReportTable.heading("time" , text="Time")
        self.AttendanceReportTable.heading("date" , text="Date")
        self.AttendanceReportTable.heading("attendance" , text="Attendance_Status")
        
        
        self.AttendanceReportTable["show"]="headings"
        self.AttendanceReportTable.pack(fill = BOTH ,expand=1 )
        self.AttendanceReportTable.bind("<ButtonRelease-1>", self.get_cursor)
        
        self.AttendanceReportTable.column("id" ,width=110)
        self.AttendanceReportTable.column("roll" ,width=100)
        self.AttendanceReportTable.column("name" ,width=140)
        self.AttendanceReportTable.column("Dep" ,width=100)
        self.AttendanceReportTable.column("time" ,width=100)
        self.AttendanceReportTable.column("date" ,width=100)
        self.AttendanceReportTable.column("attendance" ,width=120)

    
        
    def fetchData(self,rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            if len(i) == 7:
                self.AttendanceReportTable.insert("" ,END,values=i)
    def importCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(
            initialdir=os.getcwd(),
            title="Open CSV",
            filetypes=(
                ("CSV File", "*.csv"),
                ("All File", "*.*")
            ),
            parent=self.root
        )
        with open (fln) as myfile:
            csvread = csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
        self.fetchData(mydata)
        
    # export
    def exportCsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No data" ,"No data found to export" ,parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(
            initialdir=os.getcwd(),
            title="Open CSV",
            filetypes=(
                ("CSV File", "*.csv"),
                ("All File", "*.*")
            ),
            parent=self.root
            )
            with open(fln ,mode="w" ,newline="") as myfile:
                exp_write = csv.writer(myfile , delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export" ,"Your data exported to"+os.path.basename(fln) +"Successfully")
        except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
        
    def get_cursor(self ,event = ""):
        cursor_row = self.AttendanceReportTable.focus()
        content = self.AttendanceReportTable.item(cursor_row)
        rows=content["values"]
        if len(rows) < 7:   # 🔥 MOST IMPORTANT LINE
            return
        self.var_id.set(rows[0])
        self.var_roll.set(rows[1])
        self.var_name.set(rows[2])
        self.var_dep.set(rows[3])
        self.var_time.set(rows[4])
        self.var_date.set(rows[5])
        self.var_attendance.set(rows[6])
    def update_data(self):
        selected = self.AttendanceReportTable.focus()
        if selected == "":
            messagebox.showerror("Error", "Please select a record to update", parent=self.root)
            return

        updated_row = (
            self.var_id.get(),
            self.var_roll.get(),
            self.var_name.get(),
            self.var_dep.get(),
            self.var_time.get(),
            self.var_date.get(),
            self.var_attendance.get()
        )

        if "" in updated_row:
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return

        # Update Treeview
        self.AttendanceReportTable.item(selected, values=updated_row)

        # Update mydata list
        index = self.AttendanceReportTable.index(selected)
        if index < len(mydata):
            mydata[index] = list(updated_row)

        messagebox.showinfo("Success", "Attendance updated successfully", parent=self.root)

    def reset_data(self):
        self.var_id.set("")
        self.var_roll.set("")
        self.var_name.set("")
        self.var_dep.set("")
        self.var_time.set("")
        self.var_date.set("")
        self.var_attendance.set("")
        
if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
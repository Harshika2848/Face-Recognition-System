from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os

class Student:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        # variables
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_sem = StringVar()
        self.var_id = StringVar()
        self.var_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_address = StringVar()
        self.var_teacher = StringVar()
    
        # image 1
        img = Image.open("clg_image/multi face.jpg")
        img = img.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg= ImageTk.PhotoImage(img)

        f_lbl = Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0, width=500 , height=130)
        
        
        # image 2
        img1 = Image.open("clg_image/students.avif")
        img1 = img1.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg1= ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root,image=self.photoimg1)
        f_lbl.place(x=500,y=0, width=500 , height=130)
        
        
        # image 3
        img2 = Image.open("clg_image/student-attendenace-tracking.jpg")
        img2 = img2.resize((550,130),Image.Resampling.LANCZOS)
        self.photoimg2= ImageTk.PhotoImage(img2)

        f_lbl = Label(self.root,image=self.photoimg2)
        f_lbl.place(x=1000,y=0, width=550 , height=130)
        
        
        #  bg image
        img3 = Image.open("clg_image/blur.jpg")
        img3 = img3.resize((1540,710),Image.Resampling.LANCZOS)
        self.photoimg3= ImageTk.PhotoImage(img3)

        bg_img = Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=130, width=1540 , height=715)
        
        title_lbl = Label(bg_img, text="Student Management System",font=("times new roman",30,"bold"),bg="white", fg="darkgreen")
        title_lbl.place(x=0, y=0, width=1540, height=50)
        
        main_frame = Frame(bg_img, bd=2 , bg="white")
        main_frame.place(x=20,y=55, width=1480 , height=592)
        
        # left label frame
        Left_frame = LabelFrame(main_frame, bd=2,bg="white" ,relief=RIDGE, text="Student Details", font=("times new roman", 12 , "bold"))
        Left_frame.place(x=10,y=10,width=730,height=570)
        
        # image
        img_left = Image.open("clg_image/image.webp")
        img_left = img_left.resize((720,130),Image.Resampling.LANCZOS)
        self.photoimg_left= ImageTk.PhotoImage(img_left)
        f_lbl = Label(Left_frame,image=self.photoimg_left)
        f_lbl.place(x=5,y=0, width=720 , height=130)
        
        
        # current course
        current_course_frame = LabelFrame(Left_frame, bd=2,bg="white" ,relief=RIDGE, text="Current Course Information", font=("times new roman", 12 , "bold"))
        current_course_frame.place(x=5,y=135,width=720,height=120)
        
        # ---------- DATA ----------
        self.dep_course = {
            "B.Tech": ["Select Your Course","CSE Core", "CSE (AI)", "Mechanical Engineering", "Electrical Engineering"],
            "BCA": ["Select Your Course","BCA Core", "BCA (Cloud Computing)", "BCA (Cyber Security)"],
            "B.Sc": ["Select Your Course","B.Sc IT", "B.Sc CS"], 
        }

        self.course_year_sem = {
            "CSE Core": (["Select your year ","1st","2nd","3rd","4th"],
                         ["Select your semester","1st Sem","2nd Sem","3rd Sem","4th Sem","5th Sem","6th Sem","7th Sem","8th Sem"]),
            "CSE (AI)": (["Select your year ","1st","2nd","3rd","4th"],
                         ["Select your semester","1st Sem","2nd Sem","3rd Sem","4th Sem","5th Sem","6th Sem","7th Sem","8th Sem"]),
            "Mechanical Engineering": (["Select your year ","1st","2nd","3rd","4th"],
                                        ["Select your semester","1st Sem","2nd Sem","3rd Sem","4th Sem","5th Sem","6th Sem","7th Sem","8th Sem"]),
            "Electrical Engineering": (["Select your year ","1st","2nd","3rd","4th"],
                                        ["Select your semester","1st Sem","2nd Sem","3rd Sem","4th Sem","5th Sem","6th Sem","7th Sem","8th Sem"]),
            "BCA Core": (["Select your year ","1st","2nd","3rd"],
                         ["Select your semester","1st Sem","2nd Sem","3rd Sem","4th Sem","5th Sem","6th Sem"]),
            "BCA (Cloud Computing)": (["Select your year ","1st","2nd","3rd"],
                                      ["Select your semester","1st Sem","2nd Sem","3rd Sem","4th Sem","5th Sem","6th Sem"]),
            "BCA (Cyber Security)": (["Select your year ","1st","2nd","3rd"],
                                     ["Select your semester","1st Sem","2nd Sem","3rd Sem","4th Sem","5th Sem","6th Sem"]),
            "B.Sc IT":(["Select your year" ,"1st" ,"2nd","3rd"],
                    ["Select your semester","1st sem","2nd Sem","3rd Sem","4th Sem","5th Sem","6th Sem"]),
            "B.Sc CS":(["Select your year" ,"1st" ,"2nd","3rd"],
                    ["Select your semester","1st sem","2nd Sem","3rd Sem","4th Sem","5th Sem","6th Sem"])
                 
        }

        # ---------- DEPARTMENT ----------
        Label(current_course_frame, text="Department",
              font=("times new roman",12,"bold"), bg="white").grid(row=0,column=0,padx=10,sticky=W)

        self.dep_combo = ttk.Combobox(
            current_course_frame, font=("times new roman",12,"bold"),textvariable=self.var_dep,
            width=25, state="readonly"
        )
        self.dep_combo["values"] = ("Select Department","B.Tech","BCA","B.Sc")
        self.dep_combo.current(0)
        self.dep_combo.grid(row=0,column=1,padx = 5,pady=10,sticky=W)

        # ---------- COURSE ----------
        Label(current_course_frame, text="Course",
              font=("times new roman",12,"bold"), bg="white").grid(row=0,column=2,padx=10,sticky=W)

        self.course_combo = ttk.Combobox(
            current_course_frame, font=("times new roman",12,"bold"),textvariable= self.var_course,
            width=25, state="readonly"
        )
        self.course_combo.grid(row=0,column=3,pady=10,sticky=W)

        # ---------- YEAR ----------
        Label(current_course_frame, text="Year", 
              font=("times new roman",12,"bold"), bg="white").grid(row=1,column=0,padx=10,sticky=W)

        self.year_combo = ttk.Combobox(
            current_course_frame, font=("times new roman",12,"bold"),textvariable=self.var_year,
            width=25, state="readonly"
        )
        self.year_combo.grid(row=1,column=1,pady=10,sticky=W)

        # ---------- SEMESTER ----------
        Label(current_course_frame, text="Semester",
              font=("times new roman",12,"bold"), bg="white").grid(row=1,column=2,padx=10,sticky=W)

        self.sem_combo = ttk.Combobox(
            current_course_frame, font=("times new roman",12,"bold"),textvariable=self.var_sem,
            width=25, state="readonly"
        )
        self.sem_combo.grid(row=1,column=3,pady=10,sticky=W)

        # ---------- BIND ----------
        self.dep_combo.bind("<<ComboboxSelected>>", self.update_course)
        self.course_combo.bind("<<ComboboxSelected>>", self.update_year_sem)
        
        
        # class Student Information
        class_student_frame = LabelFrame(Left_frame, bd=2,bg="white" ,relief=RIDGE, text="Class Student Information", font=("times new roman", 12 , "bold"))
        class_student_frame.place(x=5,y=255,width=720,height=290)
        
        
        # student id
        studentId_frame = Label(class_student_frame, bd=2,bg="white", text="StudentID:", font=("times new roman", 12 , "bold"))
        studentId_frame.grid(row=0 , column=0 ,padx=10 ,pady=5,sticky=W)
        studentID_entry = ttk.Entry(class_student_frame , width=20 ,  textvariable=self.var_id,font=("times new roman", 12 , "bold"))
        studentID_entry.grid(row=0,column=1,padx=10 ,pady=5,sticky=W)
        # student Name
        studentname_frame = Label(class_student_frame, bd=2,bg="white", text="StudentName:", font=("times new roman", 12 , "bold"))
        studentname_frame.grid(row=0 , column=2 ,padx=10 ,pady=5,sticky=W)
        studentname_entry = ttk.Entry(class_student_frame , width=20 ,   textvariable=self.var_name,font=("times new roman", 12 , "bold"))
        studentname_entry.grid(row=0,column=3,padx=10 ,pady=5,sticky=W)
        # class division
        class_div_frame = Label(class_student_frame, bd=2,bg="white", text="Class Division:", font=("times new roman", 12 , "bold"))
        class_div_frame.grid(row=1 , column=0 ,padx=10 ,pady=5,sticky=W)
        class_div_combo = ttk.Combobox(
            class_student_frame, font=("times new roman",12,"bold"),textvariable=self.var_div,
            width=18, state="readonly"
        )
        class_div_combo["values"]=("Select division","A" ,"B","C" )
        class_div_combo.current(0)
        class_div_combo.grid(row=1,column=1 ,padx=10 ,pady=5,sticky=W)
        # Roll no.
        roll_no_frame = Label(class_student_frame, bd=2,bg="white", text="Roll No.:", font=("times new roman", 12 , "bold"))
        roll_no_frame.grid(row=1 , column=2 ,padx=10 ,pady=5,sticky=W)
        roll_no_entry = ttk.Entry(class_student_frame , width=20 ,  textvariable=self.var_roll, font=("times new roman", 12 , "bold"))
        roll_no_entry.grid(row=1,column=3,padx=10 ,pady=5,sticky=W)
        # gender
        gender_frame = Label(class_student_frame, bd=2,bg="white", text="Gender:", font=("times new roman", 12 , "bold"))
        gender_frame.grid(row=2 , column=0 ,padx=10 ,pady=5,sticky=W)
        gender_combo = ttk.Combobox(
            class_student_frame, font=("times new roman",12,"bold"),textvariable=self.var_gender,
            width=18, state="readonly"
        )
        gender_combo["values"]=("Select gender","Female" ,"Male" ,"Other")
        gender_combo.current(0)
        gender_combo.grid(row=2,column=1 ,padx=10 ,pady=5,sticky=W)
        # DOB
        dob_frame = Label(class_student_frame, bd=2,bg="white", text="DOB:", font=("times new roman", 12 , "bold"))
        dob_frame.grid(row=2 , column=2 ,padx=10 ,pady=5,sticky=W)
        dob_entry = ttk.Entry(class_student_frame , width=20 ,   textvariable=self.var_dob,font=("times new roman", 12 , "bold"))
        dob_entry.grid(row=2,column=3,padx=10 ,pady=5,sticky=W)
        # email
        email_frame = Label(class_student_frame, bd=2,bg="white", text="Email:", font=("times new roman", 12 , "bold"))
        email_frame.grid(row=3 , column=0 ,padx=10 ,pady=5,sticky=W)
        email_entry = ttk.Entry(class_student_frame , width=20 ,  textvariable=self.var_email, font=("times new roman", 12 , "bold"))
        email_entry.grid(row=3,column=1,padx=10 ,pady=5,sticky=W)
        # phone no
        phone_frame = Label(class_student_frame, bd=2,bg="white", text="Phone NO.:", font=("times new roman", 12 , "bold"))
        phone_frame.grid(row=3 , column=2 ,padx=10 ,pady=5,sticky=W)
        phone_entry = ttk.Entry(class_student_frame , width=20 ,   textvariable=self.var_phone,font=("times new roman", 12 , "bold"))
        phone_entry.grid(row=3,column=3,padx=10 ,pady=5,sticky=W)
        # address
        address_frame = Label(class_student_frame, bd=2,bg="white", text="Address:", font=("times new roman", 12 , "bold"))
        address_frame.grid(row=4 , column=0 ,padx=10 ,pady=5,sticky=W)
        address_entry = ttk.Entry(class_student_frame , width=20 ,  textvariable=self.var_address, font=("times new roman", 12 , "bold"))
        address_entry.grid(row=4,column=1,padx=10 ,pady=5,sticky=W)
        # teacher name
        teacher_frame = Label(class_student_frame, bd=2,bg="white", text="Teacher Name:", font=("times new roman", 12 , "bold"))
        teacher_frame.grid(row=4 , column=2 ,padx=10 ,pady=5,sticky=W)
        teacher_entry = ttk.Entry(class_student_frame , width=20 ,  textvariable=self.var_teacher, font=("times new roman", 12 , "bold"))
        teacher_entry.grid(row=4,column=3,padx=10 ,pady=5,sticky=W)
        
        
        # radionbtn
        self.var_radio1 = StringVar(value="Yes")
        radionbtn1 = ttk.Radiobutton(class_student_frame , variable=self.var_radio1, text="Take Photo Sample" , value="Yes")
        radionbtn1.grid(row=5 , column=0)
        radionbtn2 = ttk.Radiobutton(class_student_frame ,variable=self.var_radio1, text="No Photo Sample" , value="No")
        radionbtn2.grid(row=5 , column=1)
        
        
        # button frame
        btn_frame = Frame(class_student_frame , bd=2 , relief=RIDGE , bg="white")
        btn_frame.place(x=0 , y=200 , width=715 , height=37)
        
        # save btn
        save_btn = Button(btn_frame , text="Save" , command=self.add_data,font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=18)
        save_btn.grid(row=0 , column=0)
        # update btn
        update_btn = Button(btn_frame , text="Update" ,command=self.update_data, font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=19)
        update_btn.grid(row=0 , column=1)
        # delete btn
        delete_btn = Button(btn_frame ,command=self.delete_data, text="Delete" , font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=19)
        delete_btn.grid(row=0 , column=2)
        # reset btn
        reset_btn = Button(btn_frame , command=self.reset_data,text="Reset" , font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=19)
        reset_btn.grid(row=0 , column=3)
        
        btn_frame1 = Frame(class_student_frame , bd=2 , relief=RIDGE , bg="white")
        btn_frame1.place(x=0 , y=230 , width=715 , height=37)
        # photo sample btn
        take_photo_btn = Button(btn_frame1 ,command=self.generate_dataset, text="Take photo Sample" , font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=38)
        take_photo_btn.grid(row=1 , column=0)
        # update sample btn
        update_photo_btn = Button(btn_frame1 , text="Update photo Sample" , font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=39)
        update_photo_btn.grid(row=1 , column=1)
        
         # ================= RIGHT FRAME =================
        Right_frame = LabelFrame(
            main_frame, bd=2, bg="white", relief=RIDGE,
            text="Student Details", font=("times new roman", 12, "bold")
        )
        Right_frame.place(x=750, y=10, width=720, height=570)

        img_right = Image.open("clg_image/STUDENT.avif").resize((720,130), Image.Resampling.LANCZOS)
        self.photoimg_right = ImageTk.PhotoImage(img_right)
        Label(Right_frame, image=self.photoimg_right).place(x=2, y=0, width=712, height=130)
        
        
        
        
        # Search system
        self.var_search = StringVar()
        Search_frame = LabelFrame(Right_frame, bd=2,bg="white" ,relief=RIDGE, text="Search System:", font=("times new roman", 12 , "bold"))
        Search_frame.place(x=2,y=135,width=712,height=60)
        search_label = Label(Search_frame, bd=2,bg="red", text="Search By:", font=("times new roman", 12 , "bold") , fg="white")
        search_label.grid(row=1 , column=2 ,padx=10 ,pady=5,sticky=W)
        
        self.search_combo = ttk.Combobox(Search_frame , font=("times new roman", 12 , "bold"), state="readonly",textvariable=self.var_search )
        self.search_combo["values"]=("Select" ,"Roll_no" ,"Phone_no")
        self.search_combo.current(0)
        self.search_combo.grid(row=1 , column=3 , padx=2 , pady=0 , sticky=W)
        
        self.search_entry = ttk.Entry(Search_frame , width=15 ,font=("times new roman", 12 , "bold"))
        self.search_entry.grid(row=1,column=4,padx=10 ,pady=5,sticky=W)
        
        # search btn
        search_btn = Button(Search_frame , text="Search" , command=self.search_data,font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=12)
        search_btn.grid(row=1 , column=5 , padx=5 )
        # showall btn
        showAll_btn = Button(Search_frame , text="Show All" , font=("times new roman", 12 , "bold") , bg="blue" ,fg="white" , width=12)
        showAll_btn.grid(row=1 , column=6 ,padx=5 )
        
        
        # table frame
        table_frame = Frame(Right_frame, bd=2,bg="white" ,relief=RIDGE  )
        table_frame.place(x=2,y=210,width=712,height=336)
        scroll_x = ttk.Scrollbar(table_frame , orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame , orient=VERTICAL)
        
        self.student_table = ttk.Treeview(table_frame , columns=("dep" ,"course" ,"year" ,"sem" , "id" , "name" ,"div", "roll" ,"gender" ,"dob" ,"email" ,"phone" ,"address" ,"teacher" ,"photo") , xscrollcommand=scroll_x.set , yscrollcommand=scroll_y.set )
        scroll_x.pack(side = BOTTOM, fill=X)
        scroll_y.pack(side = RIGHT, fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
        self.student_table.heading("dep" , text="Department")
        self.student_table.heading("course" , text="Course")
        self.student_table.heading("year" , text="Year")
        self.student_table.heading("sem" , text="Semester")
        self.student_table.heading("id" , text="StudentID")
        self.student_table.heading("name" , text="Student_Name")
        self.student_table.heading("div" , text="Class Division")
        self.student_table.heading("roll" , text="Roll_No.")
        self.student_table.heading("gender" , text="Gender")
        self.student_table.heading("dob" , text="DOB")
        self.student_table.heading("email" , text="Email")
        self.student_table.heading("phone" , text="Phone")
        self.student_table.heading("address" , text="Address")
        self.student_table.heading("teacher" , text="Teacher_Name")
        self.student_table.heading("photo" , text="PhotosSampleStatus")
        self.student_table["show"]="headings"
        
        
        self.student_table.column("dep" ,width=140)
        self.student_table.column("course" ,width=100)
        self.student_table.column("year" ,width=100)
        self.student_table.column("sem" ,width=100)
        self.student_table.column("id" ,width=100)
        self.student_table.column("name" ,width=140)
        self.student_table.column("div" ,width=100)
        self.student_table.column("roll" ,width=100)
        self.student_table.column("gender" ,width=100)
        self.student_table.column("dob" ,width=100)
        self.student_table.column("email" ,width=150)
        self.student_table.column("phone" ,width=100)
        self.student_table.column("address" ,width=100)
        self.student_table.column("teacher" ,width=100)
        self.student_table.column("photo" ,width=140)
        self.student_table.pack(fill = BOTH ,expand=1 )
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()
        
        
        
        
        
        
        
        
        

    # ================= FUNCTIONS =================
    def update_course(self, event):
        dep = self.dep_combo.get()
        if dep in self.dep_course:
            self.course_combo["values"] = self.dep_course[dep]
            self.course_combo.current(0)
            self.year_combo.set("")
            self.sem_combo.set("")

    def update_year_sem(self, event):
        course = self.course_combo.get()
        if course in self.course_year_sem:
            years, sems = self.course_year_sem[course]
            self.year_combo["values"] = years
            self.sem_combo["values"] = sems
            self.year_combo.current(0)
            self.sem_combo.current(0)
    # add data
    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or self.var_id.get()=="":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="harshi",
                    database="sys"
                )
                my_cursor = conn.cursor()

                my_cursor.execute("""
                        INSERT INTO my_table
                        (Department, Course, Year, Semester, Student_id, Student_name, Class_Division,
                        Roll_no, Gender, DOB, Email, Phone_no, Address, Teacher_name, PhotoSample)
                        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                        """, (
                            self.var_dep.get(),
                            self.var_course.get(),
                            self.var_year.get(),
                            self.var_sem.get(),
                            self.var_id.get(),
                            self.var_name.get(),
                            self.var_div.get(),
                            self.var_roll.get(),
                            self.var_gender.get(),
                            self.var_dob.get(),
                            self.var_email.get(),
                            self.var_phone.get(),
                            self.var_address.get(),
                            self.var_teacher.get(),
                            self.var_radio1.get()
                        ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Student details added successfully", parent=self.root)

            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
                              # fetch data
    def fetch_data(self):
        conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="harshi",
                    database="sys"
                )
        my_cursor = conn.cursor()
        my_cursor.execute("select * from my_table")
        data = my_cursor.fetchall()
        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            
            for i in data:
                self.student_table.insert("" , END,values=i)
                conn.commit()
            conn.close()
            
        # get cursor
        
    def get_cursor(self,event=""):
        cursor_focus = self.student_table.focus()
        if cursor_focus == "":
            return
        content = self.student_table.item(cursor_focus)
        data = content["values"]
        if len(data) < 15:
            return
        self.var_dep.set(data[0])
        self.var_course.set(data[1])
        self.var_year.set(data[2])
        self.var_sem.set(data[3])
        self.var_id.set(data[4])
        self.var_name.set(data[5])
        self.var_div.set(data[6])
        self.var_roll.set(data[7])
        self.var_gender.set(data[8])
        self.var_dob.set(data[9])
        self.var_email.set(data[10])
        self.var_phone.set(data[11])
        self.var_address.set(data[12])
        self.var_teacher.set(data[13])
        self.var_radio1.set(data[14])

        # update function
    def update_data(self):
            if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or self.var_id.get()=="":
                messagebox.showerror("Error", "All fields are required", parent=self.root)
                return
            else:
                try:
                    Update = messagebox.askyesno("Update" ,"Do you want to update this student details" ,parent = self.root)
                    if Update>0:
                        conn = mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="harshi",
                        database="sys"
                        )
                        my_cursor = conn.cursor()
                        my_cursor.execute("Update my_table set Department=%s,Course=%s, Year=%s, Semester=%s, Student_name=%s, Class_Division=%s, Roll_no=%s, Gender=%s, DOB=%s, Email=%s, Phone_no=%s, Address=%s, Teacher_name=%s, PhotoSample =%s Where Student_id=%s",(
                                                                                                                                                                                                                                                self.var_dep.get(),
                                                                                                                                                                                                                                                self.var_course.get(),
                                                                                                                                                                                                                                                self.var_year.get(),
                                                                                                                                                                                                                                                self.var_sem.get(),
                                                                                                                                                                                                                                                self.var_name.get(),
                                                                                                                                                                                                                                                self.var_div.get(),
                                                                                                                                                                                                                                                self.var_roll.get(),
                                                                                                                                                                                                                                                self.var_gender.get(),
                                                                                                                                                                                                                                                self.var_dob.get(),
                                                                                                                                                                                                                                                self.var_email.get(),
                                                                                                                                                                                                                                                self.var_phone.get(),
                                                                                                                                                                                                                                                self.var_address.get(),
                                                                                                                                                                                                                                                self.var_teacher.get(),
                                                                                                                                                                                                                                                self.var_radio1.get(),
                                                                                                                                                                                                                                                self.var_id.get()
                    
                                                                                                                                        ))
                        conn.commit()
                        self.fetch_data()
                        self.reset_data()
                        conn.close()
                        messagebox.showinfo("Success", "Student Details updated successfully")
                except Exception as es:
                    messagebox.showerror("Error" ,f"Due to:{str(es)}" , parent=self.root)
                #delete function
    def delete_data(self):
        if self.var_id.get() == "":
            messagebox.showerror("Error", "Student id must be required", parent=self.root)
            return

        try:
            confirm = messagebox.askyesno(
                "Delete Student",
                f"Do you want to delete Student ID: {self.var_id.get()} ?",
                parent=self.root
            )

            if not confirm:
                return

            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="harshi",
                database="sys"
            )
            my_cursor = conn.cursor()

            my_cursor.execute(
                "DELETE FROM my_table WHERE Student_id = %s",
                (self.var_id.get(),)
            )

            conn.commit()
            conn.close()

            # ✅ UI update
            self.fetch_data()
            self.reset_data()

            messagebox.showinfo(
                "Deleted",
                "Student record deleted successfully",
                parent=self.root
            )

        except Exception as es:
            messagebox.showerror(
                "Error",
                f"Due to: {str(es)}",
                parent=self.root
            )

        
                    # reset function
                    
    def reset_data(self):
        self.var_dep.set("Select  Department")
        self.var_course.set("Select your course")
        self.var_year.set("Select your year")
        self.var_sem.set("Select semester")
        self.var_id.set("")
        self.var_name.set("")
        self.var_div.set("Select division")
        self.var_roll.set("")
        self.var_gender.set("Select gender ")
        self.var_dob.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")

                
            
    def generate_dataset(self):
        if self.var_dep.get() == "Select Department" or self.var_name.get() == "" or self.var_id.get() == "":
            messagebox.showerror("Error", "Please save student data first", parent=self.root)
            return

        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="harshi",
                database="sys"
            )
            my_cursor = conn.cursor()

            # ✅ ONLY update PhotoSample
            my_cursor.execute(
                "UPDATE my_table SET PhotoSample=%s WHERE Student_id=%s",
                ("Yes", self.var_id.get())
            )
            conn.commit()
            conn.close()

            # ================= FACE DETECTION =================
            face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

            if face_classifier.empty():
                messagebox.showerror(
                    "Error",
                    "haarcascade_frontalface_default.xml not found",
                    parent=self.root
                )
                return

            def face_cropped(img):
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                if len(faces) == 0:
                    return None
                x, y, w, h = faces[0]
                return img[y:y+h, x:x+w]

            if not os.path.exists("data"):
                os.makedirs("data")

            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                messagebox.showerror("Error", "Camera not accessible", parent=self.root)
                return

            img_id = 0
            student_id = self.var_id.get()

            while True:
                ret, frame = cap.read()
                if not ret:
                    break

                face = face_cropped(frame)
                if face is not None:
                    img_id += 1
                    face = cv2.resize(face, (450, 450))
                    face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

                    file_name = f"data/user.{student_id}.{img_id}.jpg"
                    cv2.imwrite(file_name, face)

                    cv2.putText(
                        face,
                        f"Image {img_id}",
                        (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (255, 255, 255),
                        2
                    )
                    cv2.imshow("Cropped Face", face)

                if cv2.waitKey(1) == 13 or img_id == 100:
                    break

            cap.release()
            cv2.destroyAllWindows()

            self.fetch_data()

            messagebox.showinfo(
                "Success",
                "Photo samples captured successfully!",
                parent=self.root
            )

            # ❌ RESET REMOVED (IMPORTANT FIX)

        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
    
    def search_data(self):
        if self.search_combo.get() == "Select" or self.search_entry.get() == "":
            messagebox.showerror(
                "Error",
                "Please select search option and enter value",
                parent=self.root
            )
            return

        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="harshi",
                database="sys"
            )
            my_cursor = conn.cursor()

            column = self.search_combo.get()
            value = self.search_entry.get().strip()

            if column == "Roll_no":
                value = int(value)

            query = f"SELECT * FROM my_table WHERE {column} = %s"
            my_cursor.execute(query, (value,))

            data = my_cursor.fetchall()

            self.student_table.delete(*self.student_table.get_children())

            if data:
                for row in data:
                    self.student_table.insert("", END, values=row)
            else:
                messagebox.showinfo("Not Found", "No record found", parent=self.root)

            conn.close()

        except ValueError:
            messagebox.showerror("Error", "Roll No must be a number", parent=self.root)

        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)


                
if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()
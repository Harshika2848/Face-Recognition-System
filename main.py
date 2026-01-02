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
from attendance import Attendance

class Face_recognition_system:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        
        # image 1
        img = Image.open("clg_image/clg1.jpg")
        img = img.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg= ImageTk.PhotoImage(img)

        f_lbl = Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0, width=500 , height=130)
        
        
        # image 2
        img1 = Image.open("clg_image/face.jpg")
        img1 = img1.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg1= ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root,image=self.photoimg1)
        f_lbl.place(x=500,y=0, width=500 , height=130)
        
        
        # image3
        img2 = Image.open("clg_image/clg 2.jpg")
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
        
        title_lbl = Label(bg_img, text="Facial Recognition Attendance System Software",font=("times new roman",30,"bold"),bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1540, height=50)
        
        
        # student button
        img4 = Image.open("clg_image/student.jpg")
        img4 = img4.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg4= ImageTk.PhotoImage(img4)
        
        b1 = Button(bg_img,image=self.photoimg4, command=self.student_details, cursor="hand2")
        b1.place(x=200 , y=100 ,width=220, height=220)
        
        b1_1 = Button(bg_img,text="Student Details",command=self.student_details , cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue", fg="white")
        b1_1.place(x=200 , y=300 ,width=220, height=40)
        
        
        # detect face button
        img5 = Image.open("clg_image/detection.jpg")
        img5 = img5.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg5= ImageTk.PhotoImage(img5)
        
        b1 = Button(bg_img,image=self.photoimg5, command=self.face_recognition, cursor="hand2")
        b1.place(x=500 , y=100 ,width=220, height=220)
        
        b1_1 = Button(bg_img,text="Face Detection" , command=self.face_recognition,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue", fg="white")
        b1_1.place(x=500 , y=300 ,width=220, height=40)
        
        # Attendance face button
        img6 = Image.open("clg_image/img.gif")
        img6 = img6.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg6= ImageTk.PhotoImage(img6)
        
        b1 = Button(bg_img,image=self.photoimg6,command=self.open_attendance, cursor="hand2")
        b1.place(x=800 , y=100 ,width=220, height=220)
        
        b1_1 = Button(bg_img,text="Attendance" ,command=self.open_attendance, cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue", fg="white")
        b1_1.place(x=800 , y=300 ,width=220, height=40)
        
        
        # help face button
        img7= Image.open("clg_image/help.jpg")
        img7 = img7.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg7= ImageTk.PhotoImage(img7)
        
        b1 = Button(bg_img,image=self.photoimg7,command=self.help_desk, cursor="hand2")
        b1.place(x=1100 , y=100 ,width=220, height=220)
        
        b1_1 = Button(bg_img,text="Help desk" , cursor="hand2",command=self.help_desk,font=("times new roman",15,"bold"),bg="darkblue", fg="white")
        b1_1.place(x=1100 , y=300 ,width=220, height=40)
        
        # train face button
        img8 = Image.open("clg_image/train.jpg")
        img8 = img8.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg8= ImageTk.PhotoImage(img8)
        
        b1 = Button(bg_img,image=self.photoimg8,command=self.train_classifier, cursor="hand2")
        b1.place(x=200 , y=380 ,width=220, height=220)
        
        b1_1 = Button(bg_img,text="Train Data" ,command=self.train_classifier ,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue", fg="white")
        b1_1.place(x=200 , y=580 ,width=220, height=40)
        
        # Photos face button
        img9 = Image.open("clg_image/multipls.jpg")
        img9 = img9.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg9= ImageTk.PhotoImage(img9)
        
        b1 = Button(bg_img,image=self.photoimg9, cursor="hand2")
        b1.place(x=500 , y=380 ,width=220, height=220)
        
        b1_1 = Button(bg_img,text="Photos" , cursor="hand2",command=self.open_img,font=("times new roman",15,"bold"),bg="darkblue", fg="white")
        b1_1.place(x=500 , y=580 ,width=220, height=40)
        
        # Developer face button
        img10 = Image.open("clg_image/developer.jpg")
        img10 = img10.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg10= ImageTk.PhotoImage(img10)
        
        b1 = Button(bg_img,image=self.photoimg10, cursor="hand2")
        b1.place(x=800 , y=380 ,width=220, height=220)
        
        b1_1 = Button(bg_img,text="Developer" , cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue", fg="white")
        b1_1.place(x=800 , y=580 ,width=220, height=40)
        
        # Exit face button
        img11 = Image.open("clg_image/exit.avif")
        img11 = img11.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg11= ImageTk.PhotoImage(img11)
        
        b1 = Button(bg_img,image=self.photoimg11, command=self.exit_app,cursor="hand2")
        b1.place(x=1100, y=380 ,width=220, height=220)
        
        b1_1 = Button(bg_img,text="Exit" , cursor="hand2",command=self.exit_app,font=("times new roman",15,"bold"),bg="darkblue", fg="white")
        b1_1.place(x=1100 , y=580 ,width=220, height=40)
        
        
        
        
        
        # main functions button
        
    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)
        
    def open_img(self):
        os.startfile("data")   
    
    
    def train_classifier(self):
        data_dir = "data"
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        faces = []
        ids = []

        for image in path:
            filename = os.path.split(image)[1]

            # Skip invalid files
            if not filename.endswith(".jpg"):
                continue

            parts = filename.split(".")
            if len(parts) < 3:
                continue

            try:
                id = int(parts[1])
            except ValueError:
                continue

            img = Image.open(image).convert('L')
            imageNp = np.array(img, 'uint8')

            faces.append(imageNp)
            ids.append(id)

            cv2.imshow("Training", imageNp)
            cv2.waitKey(1)==13

        ids = np.array(ids)

        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")

        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Dataset trained successfully")
        # Attendance
    def open_attendance(self):
            self.new_window = Toplevel(self.root)
            self.app = Attendance(self.new_window)
    # Attendance
    def mark_attendance(self, id, roll, name, dept):
        from datetime import datetime
        import os

        file_exists = os.path.isfile("Harshi.csv")
        today_date = datetime.now().strftime("%d-%m-%Y")
        now_time = datetime.now().strftime("%H:%M:%S")

        with open("Harshi.csv", "a+", newline="\n") as f:
            f.seek(0)
            lines = f.readlines()

            # Header add only once
            if not file_exists:
                f.write("ID,Roll,Name,Department,Time,Date,Status\n")

            for line in lines:
                entry = line.strip().split(",")
                if len(entry) > 5:
                    if entry[0] == str(id) and entry[5] == today_date:
                        return   # attendance already marked

            f.write(f"{id},{roll},{name},{dept},{now_time},{today_date},Present\n")


        
    # detection function 
    def face_recognition(self):

        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

            for (x, y, w, h) in features:
                id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                confidence = int(100 * (1 - predict / 300))

                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="harshi",
                    database="sys"
                )
                my_cursor = conn.cursor()
                my_cursor.execute(
                    "SELECT Student_name, Roll_no, Department FROM my_table WHERE Student_id=%s",
                    (id,)
                )
                result = my_cursor.fetchone()
                conn.close()

                if result and confidence > 77:
                    name, roll, dept = result

                    # ✅ Attendance only here
                    self.mark_attendance(id, roll, name, dept)

                    cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 3)
                    cv2.putText(img, f"ID: {id}", (x,y-75),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)
                    cv2.putText(img, f"Roll: {roll}", (x,y-55),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)
                    cv2.putText(img, f"Name: {name}", (x,y-30),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)
                    cv2.putText(img, f"Dept: {dept}", (x,y-5),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)
                else:
                    cv2.rectangle(img, (x,y), (x+w,y+h), (0,0,255), 3)
                    cv2.putText(img, "Unknown Face", (x,y-5),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)

            return img

        def recognize(img, clf, faceCascade):
            return draw_boundary(img, faceCascade, 1.1, 10, (255,255,255), "Face", clf)

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap = cv2.VideoCapture(0)

        while True:
            ret, img = video_cap.read()
            if not ret:
                break

            img = recognize(img, clf, faceCascade)
            cv2.imshow("Face Recognition", img)

            if cv2.waitKey(1) == 13:  # ENTER key
                break

        video_cap.release()
        cv2.destroyAllWindows()
    def exit_app(self):
        exit_confirm = messagebox.askyesno(
            "Exit",
            "Are you sure you want to exit the application?"
        )
        if exit_confirm:
            self.root.destroy()
    def help_desk(self):
        help_window = Toplevel(self.root)
        help_window.title("Help Desk")
        help_window.geometry("500x450+500+200")
        help_window.resizable(False, False)

        title = Label(
            help_window,
            text="Help Desk – Face Recognition System",
            font=("times new roman", 18, "bold"),
            fg="white",
            bg="darkblue"
        )
        title.pack(fill=X)

        info = """
    For any issues related to this software,
    please contact us using the details below:

    📧 Email: support@facerecognition.com
    📞 Phone: +91 98765 43210

    Common Issues:
    • Camera not opening
    • Face not detecting
    • Attendance not saving
    • Database connection error

    Solutions:
    ✔ Check camera permission
    ✔ Train data before recognition
    ✔ Ensure MySQL is running
    ✔ Check classifier.xml file

    Working Hours:
    🕘 9:00 AM – 6:00 PM
    (Monday to Friday)
    """

        msg = Label(
            help_window,
            text=info,
            justify=LEFT,
            font=("times new roman", 12),
            padx=20,
            pady=20
        )
        msg.pack()

        Button(
            help_window,
            text="Close",
            font=("times new roman", 12, "bold"),
            bg="darkblue",
            fg="white",
            width=12,
            command=help_window.destroy
        ).pack(pady=10)



if __name__ == "__main__":
    root = Tk()
    obj = Face_recognition_system(root)
    root.mainloop()
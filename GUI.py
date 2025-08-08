import mysql.connector
from mysql.connector import Error

def create_connection(host_name, user_name, user_password, db_name=None):
    connection = None
    try:
        if db_name:
            connection = mysql.connector.connect(
                host=host_name,
                user=user_name,
                password=user_password,
                database=db_name
            )
        else:
            connection = mysql.connector.connect(
                host=host_name,
                user=user_name,
                password=user_password
            )
        print("Connection to MySQL DB successful")
    except Error as e:
        print(f"The error '{e}' occurred")
    return connection

# Connect to MySQL server
mydb = create_connection("localhost", "root", "")

if mydb:
    mycursor = mydb.cursor()
    try:
        # Create database
        mycursor.execute("CREATE DATABASE IF NOT EXISTS Authorized_user")
        print("Database 'Authorized_user' created successfully")

        # Show databases
        mycursor.execute("SHOW DATABASES")
        for x in mycursor:
            print(x)
        
        # Drop database 'test' if exists
        mycursor.execute("DROP DATABASE IF EXISTS test")
        print("Database 'test' dropped successfully")
    except Error as e:
        print(f"The error '{e}' occurred")

    # Connect to the 'students' database
    mydb = create_connection("localhost", "root", "", "Authorized_user")

    if mydb:
        mycursor = mydb.cursor()
        try:
            # Create table
            mycursor.execute("""
            CREATE TABLE IF NOT EXISTS my_table (
                id INT AUTO_INCREMENT PRIMARY KEY,
                Name VARCHAR(50),
                Age INT,
                Address VARCHAR(50)
            )""")
            print("Table 'my_table' created successfully")

            # Show tables
            mycursor.execute("SHOW TABLES")
            for x in mycursor:
                print(x)
        except Error as e:
            print(f"The error '{e}' occurred")
            
import tkinter as tk
from tkinter import messagebox
import cv2
import os
from PIL import Image
import numpy as np
window = tk.Tk()
window.title("Face Recognition System")
#window.config(bagkground = "gray")
l1 = tk.Label(window,text = "NAME",font = ("Algerian",20))
l1.grid(column=0,row=0)
t1 = tk.Entry(window,width=50,bd=5)
t1.grid(column=1,row=0)
l2 = tk.Label(window,text = "AGE",font = ("Algerian",20))
l2.grid(column=0,row=1)
t2 = tk.Entry(window,width=50,bd=5)
t2.grid(column=1,row=1)
l3 = tk.Label(window,text = "ADDRESS",font = ("Algerian",20))
l3.grid(column=0,row=2)
t3 = tk.Entry(window,width=50,bd=5)
t3.grid(column=1,row=2)
def train_classifier():
    data_dir = "C:/Users/paulm/Desktop/aiesl/data"
    path = [os.path.join(data_dir,f) for f in os.listdir(data_dir)]
    faces = []
    ids = []
    for image in path:
        img = Image.open(image).convert('L')
        imageNp = np.array(img, 'uint8')
        id = int(os.path.split(image)[1].split(".")[1])
        faces.append(imageNp)
        ids.append(id)
    ids = np.array(ids)
    # Classifier training and saving
    clf = cv2.face.LBPHFaceRecognizer_create()
    clf.train(faces,ids)
    clf.write("Classifier.xml")
    messagebox.showinfo("Result","Training dataset completed")
b1 = tk.Button(window,text = "Training",font = ("Algerian",20),bg = "yellow",fg = "green",command = train_classifier)
b1.grid(column=0,row=4)
def detect_face():
    def draw_boundary(img,classifier,scaleFactor,minNeighbour,col,text,clf):
        gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
        features = classifier.detectMultiScale(gray,scaleFactor,minNeighbour)
        coords = []
        for (x,y,w,h) in features:
            cv2.rectangle(img,(x,y),(x+w,y+h),col,2)
            id,pred = clf.predict(gray[y:y+h,x:x+w])
            accuracy = int(100*(1-pred/300))

            mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="Authorized_user"
            )
            mycursor = mydb.cursor()
            mycursor.execute("Select name from my_table where id = " + str(id))
            s = mycursor.fetchone()
            s = '' + ''.join(s)
        
            if (accuracy>75):
                cv2.putText(img,s,(x,y-5),cv2.FONT_HERSHEY_SIMPLEX,0.8,col,1,cv2.LINE_AA)
                """if (id==2):
                    cv2.putText(img,"Jayanta",(x,y-5),cv2.FONT_HERSHEY_SIMPLEX,0.8,col,1,cv2.LINE_AA)
                if (id==3):
                    cv2.putText(img,"Suparna",(x,y-5),cv2.FONT_HERSHEY_SIMPLEX,0.8,col,1,cv2.LINE_AA)"""
            else:
                cv2.putText(img,"Unrecognized",(x,y-5),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,0,255),1,cv2.LINE_AA)
            coords = [x,y,w,h]
        return coords

    def recognize(img,clf,faceCascade):
        coords = draw_boundary(img,faceCascade,1.1,10,(255,255,255),"Face",clf)
        return img
    faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
    clf = cv2.face.LBPHFaceRecognizer_create()
    clf.read("Classifier.xml")
    vdo_capture = cv2.VideoCapture(0)
    while True:
        ret,img = vdo_capture.read()
        img = recognize(img,clf,faceCascade)
        cv2.imshow("Face Detection",img)
        if cv2.waitKey(1)==13:
            break
    vdo_capture.release()
    cv2.destroyAllWindows()
b2 = tk.Button(window,text = "Detect the face",font = ("Algerian",20),bg = "pink",fg = "black",command = detect_face)
b2.grid(column=1,row=4)
def generate_dataset():
    if(t1.get()=="" or t2.get()=="" or t3.get()==""):
        messagebox.showinfo("Result","Please provide complete details of the user")
    else:
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="Authorized_user"
            )
        mycursor = mydb.cursor()
        mycursor.execute("SELECT * from my_table")
        myres = mycursor.fetchall()
        id = 1
        for x in myres:
            id+=1
        sql = "insert into my_table(id,Name,Age,Address) values(%s,%s,%s,%s)"
        val = (id,t1.get(),t2.get(),t3.get())
        mycursor.execute(sql,val)
        mydb.commit()
        face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        def face_cropped(img):
            gray  = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_classifier.detectMultiScale(gray,1.3,5)
            # scaling factor = 1.3
            # minimum neighbour = 5
            if faces is ():
                return None
            for (x,y,w,h) in faces:
                cropped_face = img[y:y+h,x:x+w]
                # h = height
                # w = weight
            return cropped_face
        cap = cv2.VideoCapture(0)
        id = 1
        img_id = 0
        while(True):
            ret,frame = cap.read()
            if face_cropped(frame)is not None:
                img_id+=1
                face = cv2.resize(face_cropped(frame),(200,200))
                face  = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                file_path = "data/user." + str(id) + "." + str(img_id) + ".jpg"
                cv2.imwrite(file_path,face)
                cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,1,(0,235,34),2)
                # (50,50) is the origin point from where text is to be written
                # font scale = 1
                # thickness = 2
                cv2.imshow("Cropped Image",face)
                if cv2.waitKey(1) == 13 or int(img_id) == 200:
                    break
        cap.release()
        cv2.destroyAllWindows()
        messagebox.showinfo("Result","Genrating dataset completed!!!")
b3 = tk.Button(window,text = "Generate Dataset",font = ("Algerian",20),bg = "blue",fg = "white",command = generate_dataset)
b3.grid(column=2,row=4)
window.geometry("800x200")
window.mainloop()

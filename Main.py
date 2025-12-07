#importing
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox as mess
import tkinter.simpledialog as tsd
import cv2
import os
import csv
import pandas as pd
import numpy as np
from PIL import Image #Pillow Imaging Library
import datetime
import time

def assure_path_exists(path):
    dir = os.path.dirname(path)
    if not os.path.exists(dir):
        os.makedirs(dir)

def tick():
    time_string = time.strftime("%H:%M:%S")
    clock.config(text = time_string)
    clock.after(200,tick)
    
def check_haarcascadefile():
    path = "/Users/sandeepkaushal/Computer Vision/FaceRecognitionBasedAttendanceSys/Face_Recognition/haarcascade_frontalface_default.xml"
    if not os.path.isfile(path):
        mess.showerror(title="missing file",message = "haarcascade file not found.please ensure haarcascade file is in the same folder")
        window.destroy()

def save_pass():
    assure_path_exists("TrainingImageLabel/")
    exists1 = os.path.isfile("TrainingImageLabel/psd.txt")
    if exists1:
        tf = open("TrainingImageLabel/psd.txt","r")
        key = tf.read()
        tf.close()
    else:
        master.destroy()
        new_pass = tsd.askstring("Old password not found","Please enter a new password below",show = "*")
        if new_pass is None:
            mess.showwarning(title = "no password entered", message="password not set. Please try again")
        else:
            with open("TrainingImageLabel/psd.txt","w") as tf:
                tf.write(new_pass)
            mess.showinfo(title="Password Registered",message = "New password was registered succesfully")
            return
    op = old.get()
    newp = new.get()
    nnewp = nnew.get()
    if op == key:
        if newp == nnewp:
            with open("TrainingImageLabel/psd.txt","w") as txf:
                txf.write(newp)
            mess.showinfo(title = "Password Changed",message = "Password changed succesfully")
            master.destroy()
        else:
            mess.showerror(title = "error",message = "Confirm new password again")
    else:
        mess.showerror(title = "Wrong password",message = "Please enter correct old password")

def change_pass():#defining the function
    global master #set master (window) as a global variable as we are using it outside the function in line no 39
    master = tk.Tk()#create the window
    master.geometry('400x160')#giving size of whole window
    master.resizable(False,False)#cannot be resized
    master.title("Change Password")#window title
    master.configure(background="white")#setting window bacground
    lbl4 = tk.Label(master,text = "  Enter Old Password",bg = "white",font = ("times",12,"bold"))#making a label to tell the user to enter the previous password
    lbl4.place(x = 10,y = 10)#placing. the label
    global old#setting old as a global variable as we are uding it outside this function
    old = tk.Entry(master,width = 25,fg = "black",relief="solid",font = ('times',12,"bold"),show = "*")#defiming the old password entry box and when we write '*' symbol will appear to ensure privacy
    old.place(x = 180,y = 10)#placing the entry box for the old password
    lbl5 = tk.Label(master,text = "   Enter New Password",bg = "white",font = ("times",12,"bold"))#defining a label for asking the user to enter a new password
    lbl5.place(x = 10,y = 45)#placing the label
    global new#defining new(new password) as a global variable(lines outside funct. can access)
    new = tk.Entry(master,width = 25,fg = "black",relief="solid",font = ('times',12,"bold"),show = "*")#defiming the new password entry box and when we write '*' symbol will appear to ensure privacy
    new.place(x = 180,y = 45)#placing the entry box on the window
    lbl6 = tk.Label(master,text = "   Confirm New Password",bg = "white",font = ("times",12,"bold"))#making a label to tell the user to confirm the password
    lbl6.place(x = 10,y = 80)#placing the label
    global nnew#defining nnew(confirm password) as a global variable(lines outside funct. can access)
    nnew = tk.Entry(master,width = 25,fg = "black",relief="solid",font = ('times',12,"bold"),show = "*")#defiming the confirm password entry box and when we write '*' symbol will appear to ensure privacy
    nnew.place(x = 180,y = 80)#placing the entry box
    
    cancel = tk.Button(master,text = "Cancel",command = master.destroy,fg = "black",bg = "red",height = 1,width = 25,activebackground="white",font = ("times",10,"bold"))#making a button to cancel and thus terminating the window
    cancel.place(x = 200,y = 120)#placing the button
    save1 = tk.Button(master,text = "Save",command = save_pass,fg = "black",bg = "#3EC348",height = 1,width = 25,activebackground="white",font = ("times",10,"bold"))#making a button to save new password
    cancel.place(x = 10,y = 120)#placing the cancel button
    master.mainloop()#opening the window . IF this line was not there window wud close as it opened

def psw():#defining the funct.
    assure_path_exists("TrainingImageLabel/")#making sure the file exists
    exist1 = os.path.isfile("TrainingImageLabel/psd.txt")#making sure the password text file exists
    if exist1:#if it does...
        tf = open("TrainingImageLabel/psd.txt","r")#open the password text file only for reading and not editing
        key = tf.read()#and read it
        tf.close()#and then close it 
    else:#IF it doesn't ...
        new_pass = tsd.askstring("Old password not Found","Please enter a new password below",show = "*")#adding a new password
        if new_pass is None:#if nothing is entered
            mess.showwarning(title = "No password entered",message = "password not set . Please Try again")#small pop-up window will open saying that please enter a password
        else:#if something is entered
            with open("TrainingImageLabel/psd.txt","w") as tf:#open the psd file in write mode
                tf.write(new_pass)#register the new psw
            mess.showinfo(title = "Password Registered",message = "New password was registered succesfully")#show another pop up window saying pswd was registered
            return#giving the saved password back to the code
    password = tsd.askstring("Password","Enter password",show = "*")#opens a small pop up to enter the password
    if password == key:#if password is already registered
        TrainImages()#call the train image function
    elif password is None:#if no password is registered
        pass#placeholder
    else:
        mess.showerror(title = "Wrong Password",message = 'You have entered the wrong password')#show user u entered wrong pswd

def clear():
    txt.delete(0,"end")
    message1.configure(text = "1) Take Images >>> 2) Save Profile")
def clear2():
    txt2.delete(0,"end")
    message1.configure(text = "1) Take Images >>> 2) Save Profile")

def TakeImages():
    check_haarcascadefile()#checks if the Haarcascade file exists
    columns = ['SERIAL NO.','','ID','','NAME']
    assure_path_exists("StudentDetails/")
    assure_path_exists("TrainingImage/")
    serial = 0
    exist = os.path.isfile("StudentDetails/StudentDetails.csv")#checks if already exists
    if exist:#if csv file exists then..
        with open("StudentDetails/StudentDetails.csv","r") as csvFile1:#open in read mode
            reader1 = csv.reader(csvFile1)#creates a reader to read each line of csv file
            for _ in reader1:#loop runs once per row in csv
                serial+=1#each time loop runs add 1 to serial
        serial = (serial//2)
    else:#if csv doesnt exist ...
        with open("StudentDetails/StudentDetails.csv","a+",newline = "") as csvFile1:#crreates a new file
            writer = csv.writer(csvFile1)#creater a writer that can edit the csv file
            writer.writerow(columns)#write the rows
        serial = 1#start from 1
    Id = txt.get().strip()#removes spaces from the id entered
    name = txt2.get().strip()#removes the spaces from the name entered

    if (Id.isdigit() and (name.isalpha() or ' ' in name)):#checks if id is numbers and if name has spaces and letters
        cam = cv2.VideoCapture(0)#starts camera
        haarcascadepath = "/Users/sandeepkaushal/Computer Vision/FaceRecognitionBasedAttendanceSys/Face_Recognition/haarcascade_frontalface_default.xml"
        detector = cv2.CascadeClassifier(haarcascadepath)#loads haarcascade file 
        sampleNum = 0#image taken are 0
        while True:#infinite loop
            ret,img = cam.read()
            if not ret:
                print("Camera not capturing frames properly")
                break
            gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            faces = detector.detectMultiScale(gray,1.3,5)
            for (x,y,w,h) in faces:
                sampleNum +=1
                cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)
                filename = f"TrainingImage/{name}.{serial}.{Id}.{sampleNum}.jpg"
                cv2.imwrite(filename, gray[y:y+h,x:x+w])
                print(f"ImageSaved: {filename}")
                cv2.imshow("Taking images",img)
            if cv2.waitKey(100) & 0xFF == ord("q"):
                break
            elif sampleNum>=50 :
                break
        cam.release()
        cv2.destroyAllWindows()
        if sampleNum > 0:
            res = f"Images taken for ID: {Id}"
            with open("StudentDetails/StudentDetails.csv","a+",newline = "") as csvFile:
                writer = csv.writer(csvFile)
                writer.writerow([serial,'',Id,'',name])
            message1.configure(text = res)
            mess.showinfo("Success", f"{sampleNum} Images captured for {name}")
        else:
            mess.showerror("Error","No faces captured. Please Try again ")
    else:
        mess.showerror("Invalid Input","Please enter numeric ID and Name")

def TrainImages():#defining the function
    check_haarcascadefile()#checking if haarcascade file exists
    assure_path_exists("TrainingImageLabel/")#making sure the path exists and is correct
    Recognizer = cv2.face.LBPHFaceRecognizer_create()#registering a persons face
    faces,ID = getImagesAndLabels("TrainingImage")
    if len(faces) == 0:#if face is not recognised
        mess.showerror("No registrations","Please register someone first.")
        return
    Recognizer.train(faces,np.array(ID))
    Recognizer.save("/Users/sandeepkaushal/Computer Vision/FaceRecognitionBasedAttendanceSys/TrainingImageLabel/Trainer.yml")
    mess.showinfo("Success","Profile Saved and File created successfully.")
    message1.configure(text = "Profile Saved successfully")#telling user that the profile has been saved
    message.configure(text = "Total Registrations till now"+str(len(set(ID))))

def getImagesAndLabels(path):
    imagePaths = [os.path.join(path,f) for f in os.listdir(path)]#creates a list of images captured
    faces = []#defing images
    Ids = []#defining Ids
    for imagePath in imagePaths:
        pilImage = Image.open(imagePath).convert('L')#opening the image and convering it to greyscale
        imageNp = np.array(pilImage, 'uint8')
        ID = int(os.path.split(imagePath)[-1].split(".")[2])
        faces.append(imageNp)
        Ids.append(ID)
    return faces,Ids

def TrackImages():
    try:
        Recognizer = cv2.face.LBPHFaceRecognizer_create()
        Recognizer.read("/Users/sandeepkaushal/Computer Vision/FaceRecognitionBasedAttendanceSys/TrainingImageLabel/Trainer.yml")
        haarcascadePath = os.path.join(os.getcwd(),"/Users/sandeepkaushal/Computer Vision/FaceRecognitionBasedAttendanceSys/Face_Recognition/haarcascade_frontalface_default.xml")
        if not os.path.exists(haarcascadePath):
            mess.showerror("Error",f"Haarcascade file not found at :\n{haarcascadePath}")
            return
        faceCascade = cv2.CascadeClassifier(haarcascadePath)
        if not os.path.exists("StudentDetails/StudentDetails.csv"):
            mess.showerror("Error","StudentDetails.csv file is missing. Please register student first")
            return
        df = pd.read_csv("StudentDetails/StudentDetails.csv")
        cam = cv2.VideoCapture(0)
        if not cam.isOpened():
            mess.showerror("Error","Camera not Accessible.Please check if its connected or used by any other app")
            return
        font = cv2.FONT_HERSHEY_SIMPLEX
        col_names = ['Id','','Name','','Date','','Time']
        attendance = pd.DataFrame(columns = col_names)
        while True:
            ret,im = cam.read()
            if not ret:
                print("Warning: Camera Frame not Captured properly")
                break
            gray = cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
            faces = faceCascade.detectMultiScale(gray, 1.2, 5)
            for (x,y,w,h) in faces:
                Id,conf = Recognizer.predict(gray[y:y+h,x:x+w])
                if conf < 60:
                    ts = time.time()
                    date = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d')
                    timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')
                    name_row = df.loc[df['Id']==Id]['Name']
                    name = name_row.values[0] if not name_row.empty else "Unknown"
                    attendance.loc[len(attendance)] = [Id, '',name,'',date,'',timeStamp]
                    cv2.rectangle(im,(x,y),(x+w,y+h),(0,255,0),2)
                    cv2.putText(im,name,(x,y-10),font,1,(255,255,255),2)
                else:
                    cv2.rectangle(im,(x,y),(x+w,y+h),(0,0,255),2)
                    cv2.putText(im,"Unknown",(x,y-10),font,1,(255,255,255),2)
            attendance = attendance.drop_duplicates(subset = ['Id'],keep = 'first')
            cv2.imshow('Tracking',im)
            if cv2.waitKey(1) == ord('q'):
                break
        ts = time.time()
        date = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d')
        timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')
        Hour,Minute,Second = timeStamp.split(":")
        assure_path_exists("Attendance/")
        filename = f"Attendance/Attendance_{date}_{Hour}_{Minute}_{Second}.csv"
        attendance.to_csv(filename,index = False)
        cam.release()
        cv2.destroyAllWindows()
        mess.showinfo("Success",f"Attendance saved succesfully as :\n{filename}")
        print(f"Attendance file saved:{filename}")
    except Exception as e:
        mess.showerror("Error",f"An unexpected error occured:\n{e}")
        print(f"exception in track images:{e}")

window = tk.Tk() 
window.geometry("1280x720")
window.resizable(True,False)
window.title("Attendance System")
window.configure(background = "#262523")
frame1 = tk.Frame(window,bg = "#00AEFF")
frame1.place(relx=0.11,rely=0.17,relwidth=0.39,relheight=0.80)
frame2 = tk.Frame(window,bg = "#00AEFF")
frame2.place(relx=0.51,rely=0.17,relwidth=0.38,relheight=0.80)
message3 = tk.Label(window,text = "Face Recognition Based Attendance System",fg = "white",bg = "#262523",width = 55,height = 1,font=("times",29,"bold"))
message3.place(x = 10,y=10)
frame3 = tk.Frame(window,bg = "#C4C6CE")
frame3.place(relx = 0.52,rely = 0.09,relwidth=0.09,relheight=0.07)
frame4 = tk.Frame(window,bg = "#C4C6CE")
frame4.place(relx = 0.36,rely = 0.09,relwidth=0.16,relheight=0.07)
ts = time.time()
date = datetime.datetime.fromtimestamp(ts).strftime("%d-%m-%Y")
day,month,year = date.split("-")
mont = {"01":"January","02":"February","03":"March","04":"April","05":"May","06":"June","07":"July","08":"August","09":"September","10":"October","11":"November","12":"December"}
datef = tk.Label(frame4,text = day+"-"+mont[month]+"-"+year+" | ",fg = "orange",bg = "#262523",width = 55,height = 1,font = ("times",22,"bold"))
datef.pack(fill="both",expand = 1)
clock = tk.Label(frame3,fg = "orange",bg = "#262523",width = 55,height = 1,font = ("times",22,"bold"))
clock.pack(fill="both",expand = 1)
#tick()
head2 = tk.Label(frame2,text = "   for new registrations.  ",fg = "black",bg = "#3ECE48",font = ("times",17,"bold"))
head2.grid(row = 0,column = 0)
head1 = tk.Label(frame1,text = "   for already registered.  ",fg = "black",bg = "#3ECE48",font = ("times",17,"bold"))
head1.place(x = 0,y = 0)
lbl = tk.Label(frame2,text = "enter id",width = 20,height = 1,fg = "black",bg = "#00AEFF",font = ("times",17,"bold"))
lbl.place(x = 80,y=55)
txt = tk.Entry(frame2,width = 32,fg="black",font = ("times",15,"bold"))
txt.place(x = 30,y = 88)
lbl2 = tk.Label(frame2,text = "enter name",width=20,height= 1,fg = "black",bg = "#3ECE48",font = ("times",17,"bold"))
lbl2.place(x = 80,y = 140)
txt2 = tk.Entry(frame2,width = 32,fg="black",font = ("times",15,"bold"))
txt2.place(x = 30,y = 173)
message1 = tk.Label(frame2,text = "1) take images>>>2)save profile",bg = "#00AEFF",fg = "black",width = 39,height = 1,activebackground="yellow",font=("times",15,"bold"))
message1.place(x = 7,y = 230)
message = tk.Label(frame2,text = "",bg = "#00AEFF",fg = "black",width = 39,height = 1,activebackground="yellow",font=("times",16,"bold"))
message.place(x = 7,y = 450)
lbl3 = tk.Label(frame1,text = "attendance",width=20,fg = "black",bg = "#00AEFF",font = ("times",17,"bold"))
lbl3.place(x = 100,y = 115)
tv = ttk.Treeview(frame1,height = 13,columns = ("name","date","time"))
tv.column("#0",width = 82)
tv.column("name",width = 130)
tv.column("date",width = 130)
tv.column("time",width = 130)
tv.grid(row = 2,column = 0,padx = (0,0),pady = (150,0),columnspan=4)
tv.heading("#0",text = "ID")
tv.heading("name",text = "NAME")
tv.heading("date",text = "DATE")
tv.heading("time",text = "TIME")
scroll = ttk.Scrollbar(frame1,orient = "vertical",command = tv.yview)
scroll.grid(row = 2,column = 4,padx = (0,100),pady = (150,0),sticky="ns")
tv.configure(yscrollcommand=scroll.set)
clearbutton = tk.Button(frame2,text = "Clear",command = clear,fg = "black",bg = "#EA2A2A",width = 11,activebackground="white",font = ("times",11,"bold"))
clearbutton.place(x = 335,y = 86)
clearbutton2 = tk.Button(frame2,text = "Clear",command = clear2,fg = "black",bg = "#EA2A2A",width = 11,activebackground="white",font = ("times",11,"bold"))
clearbutton2.place(x = 335,y = 172)
takeimg = tk.Button(frame2,text = "Take Images",command = TakeImages,fg = "white",bg = "blue",width = 34,height = 1,activebackground="white",font=("times",15,"bold"))
takeimg.place(x = 30,y = 300)
trainimg = tk.Button(frame2,text = "Save Profile",command = psw,fg = "white",bg = "blue",width = 34,height = 1,activebackground="white",font=("times",15,"bold"))
trainimg.place(x = 30,y = 380)
trackimg = tk.Button(frame1,text = "Take Attendance",command = TrackImages,fg = "black",bg = "yellow",width = 35,height=1,activebackground="white",font=("times",15,"bold"))
trackimg.place(x = 30,y = 50)
quitwindow = tk.Button(frame1,text = "Quit",command = window.destroy,fg = "black",bg = "red",width = 35,height=1,activebackground="white",font=("times",15,"bold"))
quitwindow.place(x = 30,y = 450)


window.mainloop()
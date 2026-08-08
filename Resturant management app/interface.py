from tkinter import *
from tkinter import messagebox
from pymongo import MongoClient
import bcrypt
from PIL import Image, ImageTk
from datetime import datetime

# MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["EmployeeDB"]
collection = db["Employees"]

# Main window
obj = Tk()
obj.title("Employee Management System")
obj.geometry("1200x700")
obj.configure(bg="white")

# Logo
try:
    image = Image.open("logo.png")
    image = image.resize((680,250))
    photo = ImageTk.PhotoImage(image)
    label = Label(obj,image=photo)
    label.place(x=140,y=20)
except:
    pass

# Register user
def insert_user():
    name = name_entry.get()
    job = job_entry.get()
    dept = dept_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if "" in [name,job,dept,phone,email,password]:
        messagebox.showerror("Error","Fill all fields")
        return

    if collection.find_one({"Email":email}):
        messagebox.showerror("Error","Email already exists")
        return

    hashed_password = bcrypt.hashpw(password.encode(),bcrypt.gensalt())

    collection.insert_one({
        "Name":name,
        "Job":job,
        "Department":dept,
        "Phone":phone,
        "Email":email,
        "Password":hashed_password
    })

    messagebox.showinfo("Success","Registration Successful")

# Registration page
def registration():
    global name_entry,job_entry,dept_entry,phone_entry,email_entry,password_entry

    for widget in obj.place_slaves():
        if int(widget.winfo_x()) >= 750:
            widget.destroy()

    Label(obj,text="Employee Registration",bg="red",fg="white",
          font=("Calibri",16,"bold")).place(x=800,y=220)

    Label(obj,text="Name",bg="red",fg="white",
          font=("Calibri",12,"bold")).place(x=800,y=260)
    name_entry = Entry(obj,font=("Calibri",12),width=30)
    name_entry.place(x=800,y=290)

    Label(obj,text="Job Title",bg="red",fg="white",
          font=("Calibri",12,"bold")).place(x=800,y=320)
    job_entry = Entry(obj,font=("Calibri",12),width=30)
    job_entry.place(x=800,y=350)

    Label(obj,text="Department",bg="red",fg="white",
          font=("Calibri",12,"bold")).place(x=800,y=380)
    dept_entry = Entry(obj,font=("Calibri",12),width=30)
    dept_entry.place(x=800,y=410)

    Label(obj,text="Phone",bg="red",fg="white",
          font=("Calibri",12,"bold")).place(x=800,y=440)
    phone_entry = Entry(obj,font=("Calibri",12),width=30)
    phone_entry.place(x=800,y=470)

    Label(obj,text="Email",bg="red",fg="white",
          font=("Calibri",12,"bold")).place(x=800,y=500)
    email_entry = Entry(obj,font=("Calibri",12),width=30)
    email_entry.place(x=800,y=530)

    Label(obj,text="Password",bg="red",fg="white",
          font=("Calibri",12,"bold")).place(x=800,y=560)
    password_entry = Entry(obj,font=("Calibri",12),show="*",width=30)
    password_entry.place(x=800,y=590)

    Button(obj,text="REGISTER",bg="red",fg="white",
           font=("Calibri",12,"bold"),
           command=insert_user).place(x=860,y=630)

# Home page
def home_page(username):
    obj.withdraw()

    home = Toplevel()
    home.title("Home")
    home.geometry("1200x700")
    home.configure(bg="white")

    try:
        image = Image.open("logo.png")
        image = image.resize((250,150))
        photo = ImageTk.PhotoImage(image)
        logo = Label(home,image=photo,bg="white")
        logo.image = photo
        logo.pack(pady=20)
    except:
        pass

    Label(home,text=f"Welcome, {username}",
          font=("Calibri",26,"bold"),
          bg="white",fg="red").pack(pady=10)

    Label(home,text="Employee Management System",
          font=("Calibri",18),
          bg="white").pack()

    Label(home,
          text=datetime.now().strftime("%d-%m-%Y   %I:%M %p"),
          font=("Calibri",12),
          bg="white").pack(pady=10)

    def logout():
        home.destroy()
        obj.deiconify()

    Button(home,text="Logout",command=logout,
           bg="red",fg="white",
           font=("Calibri",12,"bold")).pack(pady=30)

# Login page
def login():
    global login_email,login_password

    for widget in obj.place_slaves():
        if int(widget.winfo_x()) >= 750:
            widget.destroy()

    Label(obj,text="Employee Login",bg="red",fg="white",
          font=("Calibri",16,"bold")).place(x=820,y=240)

    Label(obj,text="Email",bg="red",fg="white",
          font=("Calibri",12,"bold")).place(x=800,y=300)
    login_email = Entry(obj,font=("Calibri",12),width=30)
    login_email.place(x=800,y=330)

    Label(obj,text="Password",bg="red",fg="white",
          font=("Calibri",12,"bold")).place(x=800,y=370)
    login_password = Entry(obj,font=("Calibri",12),
                           show="*",width=30)
    login_password.place(x=800,y=400)

    Button(obj,text="LOGIN",bg="red",fg="white",
           font=("Calibri",12,"bold"),
           command=login_user).place(x=870,y=450)

# Check login
def login_user():
    email = login_email.get()
    password = login_password.get()

    if email == "" or password == "":
        messagebox.showerror("Error","Enter Email and Password")
        return

    user = collection.find_one({"Email":email})

    if user:
        if bcrypt.checkpw(password.encode(),user["Password"]):
            messagebox.showinfo("Success",f"Welcome {user['Name']}")
            home_page(user["Name"])
        else:
            messagebox.showerror("Error","Incorrect Password")
    else:
        messagebox.showerror("Error","User Not Found")

# Update user
def update_user():
    try:
        email = login_email.get()
    except:
        messagebox.showerror("Error","Please open Login first")
        return

    result = collection.update_one(
        {"Email":email},
        {"$set":{"Department":"IT Department"}}
    )

    if result.modified_count:
        messagebox.showinfo("Success","Department Updated")
    else:
        messagebox.showerror("Error","User Not Found or Department already updated")

# Delete user
def delete_user():
    try:
        email = login_email.get()
    except:
        messagebox.showerror("Error","Please open Login first")
        return

    result = collection.delete_one({"Email":email})

    if result.deleted_count:
        messagebox.showinfo("Success","User Deleted")
    else:
        messagebox.showerror("Error","User Not Found")

# Display users
def display_users():
    users = collection.find()
    data = ""

    for user in users:
        data += f"Name: {user.get('Name','')}\n"
        data += f"Job Title: {user.get('Job','')}\n"
        data += f"Department: {user.get('Department','')}\n"
        data += f"Phone: {user.get('Phone','')}\n"
        data += f"Email: {user.get('Email','')}\n"
        data += "-" * 50 + "\n"

    if data == "":
        data = "No Records Found"

    top = Toplevel(obj)
    top.title("Employees")
    top.geometry("600x500")

    txt = Text(top,width=70,height=25)
    txt.pack(padx=10,pady=10)
    txt.insert(END,data)

# Buttons
Button(obj,text="SIGN IN",bg="red",fg="white",
       font=("Calibri",15,"bold"),
       command=login).place(x=150,y=280)

Button(obj,text="SIGN UP",bg="red",fg="white",
       font=("Calibri",15,"bold"),
       command=registration).place(x=270,y=280)

Button(obj,text="SHOW USERS",bg="green",fg="white",
       font=("Calibri",13,"bold"),
       command=display_users).place(x=400,y=280)

Button(obj,text="UPDATE",bg="blue",fg="white",
       font=("Calibri",13,"bold"),
       command=update_user).place(x=530,y=280)

Button(obj,text="DELETE",bg="black",fg="white",
       font=("Calibri",13,"bold"),
       command=delete_user).place(x=630,y=280)

obj.mainloop()
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
import subprocess
import sys
import random

DB = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": ""
}

def copy_id():
    emp_id = e5.get().strip()
    if not emp_id:
        messagebox.showwarning("Warning","Generate an ID first.")
        return
    root.clipboard_clear()
    root.clipboard_append(emp_id)
    messagebox.showinfo("Copied",f"Employee ID {emp_id} copied successfully.")

def show():
    e5.delete(0, tk.END)
    e5.insert(0, str(random.randint(10000,99999)))

def go_back():
    root.destroy()
    subprocess.Popen([sys.executable,"FRONTPAGE.py"])

def register_user():
    name=name_entry.get().strip()
    eid=e5.get().strip()
    email=email_entry.get().strip()
    password=password_entry.get()
    confirm=confirm_password_entry.get()

    if not all((name,eid,email,password,confirm)):
        messagebox.showerror("Error","All fields are required.")
        return

    if password!=confirm:
        messagebox.showerror("Error","Passwords do not match.")
        return

    try:
        conn=mysql.connector.connect(**DB)
        cur=conn.cursor()

        cur.execute("CREATE DATABASE IF NOT EXISTS employee_attendance")
        cur.execute("USE employee_attendance")

        cur.execute("""
        CREATE TABLE IF NOT EXISTS employees(
            emp_name VARCHAR(50),
            emp_id VARCHAR(20) PRIMARY KEY,
            email VARCHAR(100) UNIQUE,
            password VARCHAR(100),
            role ENUM('employee','admin') DEFAULT 'employee',
            expected_hours TIME DEFAULT '08:00:00',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        cur.execute("""
        INSERT INTO employees
        (emp_name,emp_id,email,password,role)
        VALUES(%s,%s,%s,%s,%s)
        """,(name,eid,email,password,"employee"))

        conn.commit()
        messagebox.showinfo("Success","Registration completed successfully.")
        clear_entries()

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error",str(err))
    finally:
        try:
            cur.close()
            conn.close()
        except:
            pass

def clear_entries():
    name_entry.delete(0,tk.END)
    email_entry.delete(0,tk.END)
    password_entry.delete(0,tk.END)
    confirm_password_entry.delete(0,tk.END)
    e5.delete(0,tk.END)

root=tk.Tk()
root.title("Employee Registration")
root.geometry("540x500")
root.resizable(False,False)

try:
    img=Image.open("J3.webp").resize((540,500),Image.Resampling.LANCZOS)
    bg=ImageTk.PhotoImage(img)
    tk.Label(root,image=bg).place(relwidth=1,relheight=1)
except:
    root.configure(bg="#d9f6ff")

frame=tk.Frame(root,bg="#E0FFFF",padx=20,pady=20)
frame.place(relx=.5,rely=.5,anchor="center")

tk.Label(frame,text="EMPLOYEE REGISTRATION",font=("Arial",14,"bold"),bg="#E0FFFF").grid(row=0,column=0,columnspan=3,pady=10)

labels=["Name","Email","Password","Confirm Password"]
entries=[]
for i,t in enumerate(labels):
    tk.Label(frame,text=t+":",bg="#E0FFFF",font=("Arial",10,"bold")).grid(row=i+1,column=0,sticky="w",pady=5)
    e=tk.Entry(frame,width=28,show="*" if "Password" in t else "")
    e.grid(row=i+1,column=1,columnspan=2,padx=8,pady=5)
    entries.append(e)

name_entry,email_entry,password_entry,confirm_password_entry=entries

tk.Button(frame,text="ID Show",bg="#4CAF50",fg="white",width=10,command=show).grid(row=5,column=0,pady=10)
tk.Button(frame,text="Refresh",bg="#FF9800",fg="white",width=10,command=clear_entries).grid(row=5,column=1)
tk.Button(frame,text="Back",bg="#607D8B",fg="white",width=10,command=go_back).grid(row=5,column=2)

tk.Label(frame,text="Employee ID:",bg="#E0FFFF",font=("Arial",10,"bold")).grid(row=6,column=0,pady=10)
e5=tk.Entry(frame,width=28)
e5.grid(row=6,column=1,columnspan=2)

tk.Button(frame,text="Copy ID",bg="red",fg="white",width=12,command=copy_id).grid(row=7,column=0,pady=10)
tk.Button(frame,text="Register",bg="#4CAF50",fg="white",width=20,command=register_user).grid(row=7,column=1,columnspan=2)

root.mainloop()

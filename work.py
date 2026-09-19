"""work_v2.py
Replace your existing work.py with this file.
Compatible with login.py that passes:
python work.py EMP_ID EMP_NAME
"""
import os
import subprocess
import sys
import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta
from PIL import Image, ImageTk
import mysql.connector

DB={"host":"localhost","port":3306,"user":"root","password":"","database":"employee_attendance"}

if len(sys.argv)>=3:
    EMP_ID=sys.argv[1]
    EMP_NAME=sys.argv[2]
else:
    EMP_ID="Unknown"
    EMP_NAME="Unknown"

WORK_HOURS=8

try:
    conn=mysql.connector.connect(**DB)
    cur=conn.cursor()
    cur.execute("SELECT expected_hours FROM employees WHERE emp_id=%s",(EMP_ID,))
    r=cur.fetchone()
    if r and r[0]:
        WORK_HOURS=r[0].seconds//3600
    cur.close(); conn.close()
except:
    pass

login_time=datetime.now()
break_running=False
break_seconds=0
attendance_saved=False

def open_script(filename, *args):
    if os.path.exists(filename):
        subprocess.Popen([sys.executable, filename, *args])
    else:
        messagebox.showerror(
            "Error",
            f"{filename} not found."
        )

def toggle_break():
    global break_running
    break_running=not break_running
    break_btn.config(text="Resume" if break_running else "Break",
                     bg="green" if break_running else "orange")

def update_break():
    global break_seconds
    if break_running:
        break_seconds+=1
    h=break_seconds//3600
    m=(break_seconds%3600)//60
    s=break_seconds%60
    break_label.config(text=f"Break Time : {h:02}:{m:02}:{s:02}")
    root.after(1000,update_break)

def logout():
    global attendance_saved
    if attendance_saved:
        root.destroy()
        
        return
    attendance_saved=True
    logout_time=datetime.now()
    worked=logout_time-login_time-timedelta(seconds=break_seconds)
    if worked.total_seconds()<0:
        worked=timedelta(0)
    expected=login_time+timedelta(hours=WORK_HOURS,seconds=break_seconds)
    try:
        conn=mysql.connector.connect(**DB)
        cur=conn.cursor()
        cur.execute("""INSERT INTO attendance
        (employee_id,employee_name,attendance_date,login_time,logout_time,
        break_time,working_hours,expected_logout,status)
        VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        (EMP_ID,EMP_NAME,logout_time.date(),login_time.time(),
         logout_time.time(),str(timedelta(seconds=break_seconds)).split(".")[0],
         str(worked).split(".")[0],expected.time(),"Present"))
        conn.commit()
        cur.close(); conn.close()
        messagebox.showinfo("Success","Attendance saved successfully.")
        open_script("FRONTPAGE.py")#................(((())))
    except Exception as e:
        messagebox.showerror("Database Error",str(e))
    root.destroy()

def update():
    now=datetime.now()
    worked=(now-login_time)-timedelta(seconds=break_seconds)
    remain=timedelta(hours=WORK_HOURS)-worked
    if remain.total_seconds()<0:
        remain=timedelta()
    expected=login_time+timedelta(hours=WORK_HOURS,seconds=break_seconds)
    name_lbl.config(text=f"Employee Name : {EMP_NAME}")
    id_lbl.config(text=f"Employee ID : {EMP_ID}")
    date_lbl.config(text=f"Date : {now:%d-%m-%Y}")
    login_lbl.config(text=f"Login Time : {login_time:%I:%M:%S %p}")
    current_lbl.config(text=f"Current Time : {now:%I:%M:%S %p}")
    remain_lbl.config(text=f"Remaining Time : {str(remain).split('.')[0]}")
    out_lbl.config(text=f"Expected Logout : {expected:%I:%M:%S %p}")
    root.after(1000,update)

root=tk.Tk()
root.title("Employee Dashboard")
root.geometry("900x550")
try:
    bg=ImageTk.PhotoImage(Image.open("background.jpg").resize((900,550)))
    tk.Label(root,image=bg).place(relwidth=1,relheight=1)
except:
    root.configure(bg="#2c3e50")

frame=tk.Frame(root,bg="white",bd=3,relief="ridge")
frame.place(relx=.5,rely=.5,anchor="center",width=720,height=470)
tk.Label(frame,text="EMPLOYEE DASHBOARD",font=("Arial",20,"bold"),bg="white",fg="navy").pack(pady=10)
info=tk.Frame(frame,bg="white")
info.pack(fill="x",padx=25)

labels=[]
for _ in range(8):
    l=tk.Label(info,bg="white",font=("Arial",12,"bold"),anchor="w")
    l.pack(fill="x",pady=4)
    labels.append(l)

name_lbl,id_lbl,date_lbl,login_lbl,current_lbl,break_label,remain_lbl,out_lbl=labels

btn=tk.Frame(frame,bg="white")
btn.pack(pady=20)

break_btn=tk.Button(btn,text="Break",bg="orange",width=14,command=toggle_break)
break_btn.grid(row=0,column=0,padx=8)
tk.Button(btn,text="Hourly Check",bg="skyblue",width=14,
command=lambda:messagebox.showinfo("Hourly Check",f"Checked at {datetime.now():%I:%M:%S %p}")).grid(row=0,column=1,padx=8)
tk.Button(btn,text="Logout",bg="red",fg="white",width=14,command=logout).grid(row=0,column=2,padx=8)

update()
update_break()
root.mainloop()

# admin_dashboard_pro_v2.py
# Professional Admin Dashboard
import tkinter as tk
import os
import sys
import subprocess
from tkinter import ttk, messagebox
from openpyxl import Workbook
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
from datetime import datetime
import mysql.connector

DB={"host":"localhost","port":3306,"user":"root","password":"","database":"employee_attendance"}

root=tk.Tk()
root.title("Employee Attendance Management System")
root.geometry("1280x720")
root.configure(bg="#eef5ff")

style=ttk.Style()
style.theme_use("clam")
style.configure("Treeview",rowheight=28,font=("Segoe UI",10))
style.configure("Treeview.Heading",font=("Segoe UI",10,"bold"),background="#0B3D91",foreground="white")

search_var=tk.StringVar()
date_var=tk.StringVar()

top=tk.Frame(root,bg="#0B3D91",height=70)
top.pack(fill="x")
tk.Label(top,text="EMPLOYEE ATTENDANCE MANAGEMENT SYSTEM",bg="#0B3D91",fg="white",font=("Segoe UI",22,"bold")).pack(pady=15)

bar=tk.Frame(root,bg="#eef5ff")
bar.pack(fill="x",padx=15,pady=10)
tk.Label(bar,text="Search").grid(row=0,column=0)
tk.Entry(bar,textvariable=search_var,width=25).grid(row=0,column=1,padx=5)
tk.Label(bar,text="Date (YYYY-MM-DD)").grid(row=0,column=2)
tk.Entry(bar,textvariable=date_var,width=15).grid(row=0,column=3,padx=5)

stats=tk.Frame(root,bg="#eef5ff")
stats.pack(fill="x",padx=15)
vals={}
for name,color in [("TOTAL","#3498db"),("PRESENT","#2ecc71"),("OTHER","#e74c3c"),("EMPLOYEES","#f39c12")]:
    f=tk.Frame(stats,bg=color,width=180,height=70)
    f.pack(side="left",padx=5)
    f.pack_propagate(False)
    tk.Label(f,text=name,bg=color,fg="white").pack()
    lbl=tk.Label(f,text="0",bg=color,fg="white",font=("Segoe UI",18,"bold"))
    lbl.pack()
    vals[name]=lbl

frame=tk.Frame(root)
frame.pack(fill="both",expand=True,padx=15,pady=10)
cols=("Employee ID","Employee Name","Date","Login","Logout","Break","Working Hours","Status")
tree=ttk.Treeview(frame,columns=cols,show="headings")
for c in cols:
    tree.heading(c,text=c)
    tree.column(c,width=145,anchor="center")
tree.pack(side="left",fill="both",expand=True)
ttk.Scrollbar(frame,orient="vertical",command=tree.yview).pack(side="right",fill="y")

def open_script(filename, *args):
    if os.path.exists(filename):
        subprocess.Popen([sys.executable, filename, *args])
    else:
        messagebox.showerror(
            "Error",
            f"{filename} not found."
        )

def handle_back():

    root.destroy()
    open_script("FRONTPAGE.py")

    
def load():
    for i in tree.get_children():
        tree.delete(i)
    conn=mysql.connector.connect(**DB)
    cur=conn.cursor()
    q="SELECT employee_id,employee_name,attendance_date,login_time,logout_time,break_time,working_hours,status FROM attendance"
    cond=[];params=[]
    if search_var.get().strip():
        cond.append("(employee_id LIKE %s OR employee_name LIKE %s)")
        like="%"+search_var.get().strip()+"%"
        params.extend([like,like])
    if date_var.get().strip():
        cond.append("attendance_date=%s")
        params.append(date_var.get().strip())
    if cond:
        q+=" WHERE "+" AND ".join(cond)
    q+=" ORDER BY attendance_id DESC"
    cur.execute(q,params)
    rows=cur.fetchall()
    present=0;emps=set()
    for r in rows:
        tree.insert("",tk.END,values=r)
        emps.add(r[0])
        if str(r[7]).lower()=="present":
            present+=1
    vals["TOTAL"].config(text=str(len(rows)))
    vals["PRESENT"].config(text=str(present))
    vals["OTHER"].config(text=str(len(rows)-present))
    vals["EMPLOYEES"].config(text=str(len(emps)))
    cur.close();conn.close()

def export_excel():
    wb=Workbook();ws=wb.active
    ws.append(list(cols))
    for item in tree.get_children():
        ws.append(tree.item(item)["values"])
    name=f"Attendance_Report_{datetime.now():%Y%m%d_%H%M%S}.xlsx"
    wb.save(name)
    messagebox.showinfo("Success",f"Saved:\n{name}")

def export_pdf():
    data=[list(cols)]
    for item in tree.get_children():
        data.append(list(tree.item(item)["values"]))
    name=f"Attendance_Report_{datetime.now():%Y%m%d_%H%M%S}.pdf"
    pdf=SimpleDocTemplate(name)
    t=Table(data)
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),1,colors.black),
                           ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#0B3D91")),
                           ("TEXTCOLOR",(0,0),(-1,0),colors.white),
                           ("ALIGN",(0,0),(-1,-1),"CENTER")]))
    pdf.build([t])
    messagebox.showinfo("Success",f"Saved:\n{name}")

btn=tk.Frame(root,bg="#eef5ff")
btn.pack(fill="x",padx=15,pady=10)
tk.Button(btn,text="Search",command=load,bg="#27ae60",fg="white").pack(side="left",padx=4)
tk.Button(btn,text="Refresh",command=lambda:(search_var.set(""),date_var.set(""),load()),bg="#2980b9",fg="white").pack(side="left",padx=4)
tk.Button(btn,text="Export Excel",command=export_excel,bg="#16a085",fg="white").pack(side="right",padx=4)
tk.Button(btn,text="Export PDF",command=export_pdf,bg="#8e44ad",fg="white").pack(side="right",padx=4)


tk.Button(
    btn,
    text="Go Back",
    bg="#F44336",
    fg="white",
    font=("Helvetica", 10, "bold"),
    command=handle_back
).pack(
    side="right",
    padx=4
)
load()
root.mainloop()

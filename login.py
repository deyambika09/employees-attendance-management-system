import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox
import mysql.connector
from PIL import Image, ImageTk

# ==========================
# DATABASE CONFIGURATION
# ==========================

DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "",
    "database": "employee_attendance"
}

# ==========================
# OPEN OTHER FILES
# ==========================

def open_script(filename, *args):
    if os.path.exists(filename):
        subprocess.Popen([sys.executable, filename, *args])
    else:
        messagebox.showerror(
            "Error",
            f"{filename} not found."
        )

# ==========================
# LOGIN FUNCTION
# ==========================

def handle_submit():

    emp_id = eid_entry.get().strip()
    password = pass_entry.get().strip()

    if not emp_id or not password:
        messagebox.showwarning(
            "Input Error",
            "Please enter Employee ID and Password."
        )
        return

    try:

        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT emp_name, emp_id, role
            FROM employees
            WHERE emp_id=%s AND password=%s
        """, (emp_id, password))

        result = cursor.fetchone()

        cursor.close()
        conn.close()

        if result:

            emp_name = result[0]
            emp_id = result[1]
            role = str(result[2]).lower()

            messagebox.showinfo(
                "Login Successful",
                f"Welcome {emp_name}"
            )

            root.destroy()

            # ==========================
            # ADMIN LOGIN
            # ==========================

            if role == "admin":

                open_script("admin_dashboard.py")

            # ==========================
            # EMPLOYEE LOGIN
            # ==========================

            else:

                open_script(
                    "work.py",
                    str(emp_id),
                    emp_name
                )

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid Employee ID or Password."
            )

    except mysql.connector.Error as err:

        messagebox.showerror(
            "Database Error",
            str(err)
        )

# ==========================
# REFRESH
# ==========================

def handle_refresh():

    eid_entry.delete(0, tk.END)
    pass_entry.delete(0, tk.END)

# ==========================
# GO BACK
# ==========================

def handle_back():

    root.destroy()
    open_script("FRONTPAGE.py")

# ==========================
# MAIN WINDOW
# ==========================

root = tk.Tk()
root.title("Employee Login")
root.geometry("800x500")
root.resizable(False, False)

# ==========================
# BACKGROUND
# ==========================

try:

    bg = Image.open("img.png")
    bg = bg.resize((800, 500), Image.Resampling.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg)

    tk.Label(
        root,
        image=bg_photo
    ).place(
        relwidth=1,
        relheight=1
    )

except:

    root.configure(bg="#2C3E50")

# ==========================
# LOGIN FRAME
# ==========================

frame = tk.Frame(
    root,
    bg="#FAFC79",
    bd=2,
    relief="ridge"
)

frame.place(
    relx=0.5,
    rely=0.5,
    anchor="center",
    width=420,
    height=340
)

# ==========================
# TITLE
# ==========================

tk.Label(
    frame,
    text="EMPLOYEE LOGIN",
    font=("Helvetica", 18, "bold"),
    bg="#FAFC79"
).pack(pady=20)

# ==========================
# EMPLOYEE ID
# ==========================

tk.Label(
    frame,
    text="Employee ID",
    bg="#FAFC79",
    font=("Helvetica", 11, "bold")
).pack(anchor="w", padx=40)

eid_entry = tk.Entry(
    frame,
    font=("Helvetica", 11)
)

eid_entry.pack(
    fill="x",
    padx=40,
    pady=(0, 15),
    ipady=4
)

# ==========================
# PASSWORD
# ==========================

tk.Label(
    frame,
    text="Password",
    bg="#FAFC79",
    font=("Helvetica", 11, "bold")
).pack(anchor="w", padx=40)

pass_entry = tk.Entry(
    frame,
    font=("Helvetica", 11),
    show="*"
)

pass_entry.pack(
    fill="x",
    padx=40,
    pady=(0, 20),
    ipady=4
)

# ==========================
# LOGIN BUTTON
# ==========================

tk.Button(
    frame,
    text="Login",
    bg="#4CAF50",
    fg="white",
    font=("Helvetica", 12, "bold"),
    activebackground="#45A049",
    command=handle_submit
).pack(
    fill="x",
    padx=40,
    ipady=5
)

# ==========================
# BOTTOM BUTTONS
# ==========================

bottom = tk.Frame(
    frame,
    bg="#FAFC79"
)

bottom.pack(
    fill="x",
    padx=40,
    pady=20
)

tk.Button(
    bottom,
    text="Refresh",
    bg="#2196F3",
    fg="white",
    font=("Helvetica", 10, "bold"),
    command=handle_refresh
).pack(
    side="left",
    expand=True,
    fill="x",
    padx=(0, 5)
)

tk.Button(
    bottom,
    text="Go Back",
    bg="#F44336",
    fg="white",
    font=("Helvetica", 10, "bold"),
    command=handle_back
).pack(
    side="right",
    expand=True,
    fill="x",
    padx=(5, 0)
)

root.mainloop()

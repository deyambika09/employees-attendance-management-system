import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import subprocess  # Imported to handle launching registration.py
import sys

# --- Button Event Functions ---
def open_register():
    messagebox.showinfo("WELCOME TO AIMS", "CREATE YOUR EMPLOYEE ID...")
    try:
        # Close the current registration window
        root.destroy()
        # Open index.py using the current Python executable
        subprocess.Popen([sys.executable, "reg1.py"])
    except Exception as e:
        messagebox.showerror("Error", f"Could not open reg1.py: {e}")

def open_exit():
    root.destroy()
    
def open_login():
    messagebox.showinfo("Navigation", "Redirecting to Login Page...")
    try:
        # Close the current registration window
        root.destroy()
        # Open index.py using the current Python executable
        subprocess.Popen([sys.executable, "login.py"])
    except Exception as e:
        messagebox.showerror("Error", f"Could not open login.py: {e}")

def open_data():
    messagebox.showinfo("Navigation", "Redirecting to database Page...")
    try:
        # Close the current registration window
        root.destroy()
        # Open index.py using the current Python executable
        subprocess.Popen([sys.executable, "admin_dashboard.py"])
    except Exception as e:
        messagebox.showerror("Error", f"Could not open login.py: {e}")

    
# --- Main Window Setup ---
root = tk.Tk()
root.title("Employee login")
root.geometry("500x800")  # Set a standard desktop window size
root.resizable(False, False)  # Keep window size fixed for perfect image alignment

# --- Background Image Setup ---
IMAGE_PATH = "background.webp"  # <-- Change this to your image filename
    
if os.path.exists(IMAGE_PATH):
    # Load and resize the image to fit the window exactly
    bg_image = Image.open(IMAGE_PATH)
    bg_image = bg_image.resize((500,340), Image.Resampling.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_image)

    # Create a label to hold the background image
    bg_label = tk.Label(root, image=bg_photo)
    bg_label.place(x=0, y=-220, relwidth=1, relheight=1)
else:
    # Fallback background color if the image is missing
    bg_label = tk.Label(root, bg="#2c3e50")
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
    print(
        f"Warning: '{IMAGE_PATH}' not found. Using a dark fallback background."
    )

# --- UI Elements (Placed on top of the background) ---

# Project Title
title_label = tk.Label(
    root,
    text="AIMS LOGIN",
    font=("Helvetica", 28, "bold"),
    fg="#1a1a1a",  # White text
    bg="#ffffff",  # Dark solid background strip for readability
    padx=150,
    pady=10,
)

# Positioned near the top center
title_label.pack(pady=10)

# Frame to cleanly group the navigation buttons side-by-side
button_frame = tk.Frame(root, bg="")
button_frame.pack(pady=250)

# Register Button
register_btn = tk.Button(
    button_frame,
    text="Register",
    font=("Arial", 14, "bold"),
    bg="#DC143C",  # Nice blue color
    fg="white",
    width=15,
    height=2,
    bd=3,  # Flat modern look
    cursor="hand2",
    command=open_register,
)
register_btn.grid(row=0, column=0, padx=35)

# Login Button
login_btn = tk.Button(
    button_frame,
    text="Login",
    font=("Arial", 14, "bold"),
    bg="#2ecc71",  # Nice green color
    fg="white",
    width=15,
    height=2,
    bd=3,
    cursor="hand2",
    command=open_login,
)
login_btn.grid(row=0, column=1, padx=35)


# 
data_btn = tk.Button(
    button_frame,
    text="DATA",
    font=("Arial", 14, "bold"),
    bg="#e8df89",  # lite yellow
    fg="black",
    width=14,
    height=1,
    bd=1,
    cursor="hand2",
    command=open_data,
)
data_btn.grid(row=3, column=0, padx=25)

exit_btn = tk.Button(
    button_frame,
    text="EXIT",
    font=("Arial", 14, "bold"),
    bg="#e8df89",  # lite yellow
    fg="black",
    width=14,
    height=1,
    bd=1,
    cursor="hand2",
    command=open_exit,
)
exit_btn.grid(row=3, column=1, padx=25)
# Start the application loop
root.mainloop()

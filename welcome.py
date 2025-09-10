import tkinter as tk
from login import LoginPage

def start_app():
    root.destroy()
    login_root = tk.Tk()
    LoginPage(login_root)
    login_root.mainloop()

root = tk.Tk()
root.title("Welcome")
root.geometry("400x300")
tk.Label(root, text="Welcome to Library Management System", font=("Arial", 16)).pack(pady=50)
tk.Button(root, text="Enter", command=start_app, width=20).pack(pady=20)
root.mainloop()

import tkinter as tk
from tkinter import messagebox
from dashboard import Dashboard

class LoginPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("300x250")

        tk.Label(root, text="Username").pack(pady=5)
        self.username_entry = tk.Entry(root)
        self.username_entry.pack(pady=5)

        tk.Label(root, text="Password").pack(pady=5)
        self.password_entry = tk.Entry(root, show="*")
        self.password_entry.pack(pady=5)

        tk.Button(root, text="Login", command=self.login).pack(pady=20)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if username == "admin" and password == "admin":
            role = "admin"
        elif username.startswith("student") and password == "student":
            role = "student"
        else:
            messagebox.showerror("Login Failed", "Invalid credentials")
            return

        messagebox.showinfo("Login Success", f"Welcome {role.capitalize()}")
        self.root.destroy()
        dashboard_root = tk.Tk()
        Dashboard(dashboard_root, role)
        dashboard_root.mainloop()

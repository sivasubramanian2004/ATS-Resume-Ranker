import customtkinter as ctk
from tkinter import messagebox
from db import get_connection

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

WIN_W, WIN_H = 520, 600


def start_main_ats_app():
    from main_app import ATSApp
    ATSApp().mainloop()


# -------------------------------------------
# BASE WINDOW (COMMON DESIGN FOR BOTH PAGES)
# -------------------------------------------
class BaseAuthWindow(ctk.CTk):
    def __init__(self, title):
        super().__init__()
        self.title(title)
        self.geometry(f"{WIN_W}x{WIN_H}")
        self.resizable(False, False)

        # TOP BLUE HEADER BAR
        header = ctk.CTkFrame(self, fg_color="#0a84ff", height=130, corner_radius=0)
        header.pack(fill="x")

        ctk.CTkLabel(header,
                     text="ATS RESUME RANKER",
                     font=ctk.CTkFont(size=26, weight="bold"),
                     text_color="white").place(relx=0.5, rely=0.6, anchor="center")

        # CENTER CARD
        self.card = ctk.CTkFrame(self, corner_radius=15,
                                 fg_color=("gray15", "white"),
                                 border_width=2, border_color="#0a84ff")
        self.card.pack(pady=30, padx=30, fill="both", expand=True)


# -------------------------------------------
# SIGN UP WINDOW
# -------------------------------------------
class SignUpWindow(BaseAuthWindow):
    def __init__(self):
        super().__init__("Create Account — ATS Resume Ranker")

        ctk.CTkLabel(self.card, text="Create Account",
                     font=ctk.CTkFont(size=24, weight="bold")).pack(pady=(20, 10))

        self.name = ctk.CTkEntry(self.card, placeholder_text="Full Name", height=48, corner_radius=12)
        self.email = ctk.CTkEntry(self.card, placeholder_text="Email", height=48, corner_radius=12)
        self.password = ctk.CTkEntry(self.card, placeholder_text="Password", show="*", height=48, corner_radius=12)

        self.name.pack(pady=10, padx=30, fill="x")
        self.email.pack(pady=10, padx=30, fill="x")
        self.password.pack(pady=10, padx=30, fill="x")

        ctk.CTkButton(self.card, text="Create Account",
                      height=48, corner_radius=12,
                      command=self.register_user).pack(pady=20, padx=30, fill="x")

        ctk.CTkButton(self.card, text="Already have an account? Login",
                      fg_color="transparent", text_color="#0a84ff",
                      command=self.go_login).pack(pady=5)

    def register_user(self):
        name = self.name.get().strip()
        email = self.email.get().strip()
        password = self.password.get().strip()

        if not name or not email or not password:
            messagebox.showerror("Error", "All fields are required.")
            return

        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                           (name, email, password))
            conn.commit()
            messagebox.showinfo("Success", "Account created successfully!")
            self.destroy()
            LoginWindow()

        except Exception:
            messagebox.showerror("Error", "Email already exists. Try logging in.")
        finally:
            conn.close()

    def go_login(self):
        self.destroy()
        LoginWindow()


# -------------------------------------------
# LOGIN WINDOW
# -------------------------------------------
class LoginWindow(BaseAuthWindow):
    def __init__(self):
        super().__init__("Login — ATS Resume Ranker")

        ctk.CTkLabel(self.card, text="Welcome Back!",
                     font=ctk.CTkFont(size=24, weight="bold")).pack(pady=(20, 10))

        self.email = ctk.CTkEntry(self.card, placeholder_text="Email",
                                  height=48, corner_radius=12)
        self.password = ctk.CTkEntry(self.card, placeholder_text="Password",
                                     show="*", height=48, corner_radius=12)

        self.email.pack(pady=10, padx=30, fill="x")
        self.password.pack(pady=10, padx=30, fill="x")

        ctk.CTkButton(self.card, text="Login",
                      height=48, corner_radius=12,
                      command=self.login_user).pack(pady=20, padx=30, fill="x")

        ctk.CTkButton(self.card, text="Create New Account",
                      fg_color="transparent", text_color="#0a84ff",
                      command=self.go_signup).pack(pady=5)

    def login_user(self):
        email = self.email.get().strip()
        password = self.password.get().strip()

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE email=%s AND password=%s",
                       (email, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            messagebox.showinfo("Success", "Login Successful!")
            self.destroy()
            start_main_ats_app()
        else:
            messagebox.showerror("Error", "Invalid email or password")

    def go_signup(self):
        self.destroy()
        SignUpWindow()

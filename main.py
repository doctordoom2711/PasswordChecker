import tkinter as tk
from tkinter import ttk

def check_password_strength():
    password = entry_password.get()
    length = len(password)
    
    if length == 0:
        strength = ""
        color = "#cccccc"
        message = "Enter a password"
        progress = 0
    elif length < 6:
        strength = "Weak"
        color = "#f44336"
        message = "Password is too short"
        progress = 25
    elif length < 10:
        strength = "Moderate"
        color = "#ff9800"
        message = "Password length is acceptable"
        progress = 50
    elif length < 14:
        strength = "Strong"
        color = "#4CAF50"
        message = "Good password length"
        progress = 75
    else:
        strength = "Very Strong"
        color = "#2196F3"
        message = "Excellent password length"
        progress = 100
    
    result_label.config(text=f"Strength: {strength}", fg=color)
    message_label.config(text=message, fg=color)
    length_label.config(text=f"Length: {length} characters")
    
    # Update progress bar
    progress_bar['value'] = progress
    progress_bar.config(style=get_progress_style(strength))

def get_progress_style(strength):
    if strength == "Weak":
        return "Weak.Horizontal.TProgressbar"
    elif strength == "Moderate":
        return "Moderate.Horizontal.TProgressbar"
    elif strength == "Strong":
        return "Strong.Horizontal.TProgressbar"
    elif strength == "Very Strong":
        return "VeryStrong.Horizontal.TProgressbar"
    else:
        return "TProgressbar"

def toggle_password():
    if show_password_var.get():
        entry_password.config(show="")
    else:
        entry_password.config(show="*")

# Create main window
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("450x350")
root.resizable(False, False)
root.config(bg="#f5f5f5")

# Configure progress bar styles
style = ttk.Style()
style.theme_use('default')
style.configure("Weak.Horizontal.TProgressbar", foreground='#f44336', background='#f44336')
style.configure("Moderate.Horizontal.TProgressbar", foreground='#ff9800', background='#ff9800')
style.configure("Strong.Horizontal.TProgressbar", foreground='#4CAF50', background='#4CAF50')
style.configure("VeryStrong.Horizontal.TProgressbar", foreground='#2196F3', background='#2196F3')

# Title
title_label = tk.Label(root, text="Password Strength Checker", 
                       font=("Arial", 18, "bold"), bg="#f5f5f5", fg="#333")
title_label.pack(pady=20)

# Input frame
input_frame = tk.Frame(root, bg="#f5f5f5")
input_frame.pack(pady=10)

label_password = tk.Label(input_frame, text="Enter Password:", 
                         font=("Arial", 11), bg="#f5f5f5")
label_password.pack(anchor="w", padx=20)

entry_password = tk.Entry(input_frame, width=35, font=("Arial", 12), show="*")
entry_password.pack(padx=20, pady=5)
entry_password.bind('<KeyRelease>', lambda e: check_password_strength())

# Show password checkbox
show_password_var = tk.BooleanVar()
show_password_check = tk.Checkbutton(input_frame, text="Show Password", 
                                     variable=show_password_var,
                                     command=toggle_password, bg="#f5f5f5",
                                     font=("Arial", 9))
show_password_check.pack(anchor="w", padx=20, pady=5)

# Progress bar
progress_bar = ttk.Progressbar(root, length=350, mode='determinate', maximum=100)
progress_bar.pack(pady=15)

# Results frame
results_frame = tk.Frame(root, bg="#ffffff", relief=tk.RIDGE, bd=2)
results_frame.pack(pady=10, padx=30, fill=tk.BOTH)

result_label = tk.Label(results_frame, text="Strength: ", 
                       font=("Arial", 14, "bold"), bg="#ffffff")
result_label.pack(pady=5)

length_label = tk.Label(results_frame, text="Length: 0 characters", 
                       font=("Arial", 10), bg="#ffffff", fg="#666")
length_label.pack(pady=3)

message_label = tk.Label(results_frame, text="Enter a password", 
                        font=("Arial", 10), bg="#ffffff", fg="#666")
message_label.pack(pady=3)

# Info label
info_label = tk.Label(root, text="Strength based on password length:\n" +
                     "< 6: Weak | 6-9: Moderate | 10-13: Strong | 14+: Very Strong",
                     font=("Arial", 8), bg="#f5f5f5", fg="#888")
info_label.pack(pady=10)

# Start the application
root.mainloop()
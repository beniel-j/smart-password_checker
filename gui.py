import customtkinter as ctk
import random
import string
from password_checker import validate_password

# -------------------------------
# Utility: Generate secure password
# -------------------------------
def generate_password():
    words = ["Blue", "Green", "Sky", "Tech", "Smart", "Code", "Future", "Life"]
    word = random.choice(words)
    number = str(random.randint(10, 99))
    symbol = random.choice("!@#$%^&*")
    return word + symbol + number + random.choice(words)

# -------------------------------
# Password strength scoring
# -------------------------------
def password_strength(password):
    score = 0
    reasons = []

    if len(password) >= 8:
        score += 1
        reasons.append("✅ Length is good")
    else:
        reasons.append("❌ Too short")

    if any(c.islower() for c in password) and any(c.isupper() for c in password):
        score += 1
        reasons.append("✅ Has upper & lower case")
    else:
        reasons.append("❌ Missing case variety")

    if any(c.isdigit() for c in password):
        score += 1
        reasons.append("✅ Contains numbers")
    else:
        reasons.append("❌ Missing numbers")

    if any(c in string.punctuation for c in password):
        score += 1
        reasons.append("✅ Contains symbols")
    else:
        reasons.append("❌ Missing symbols")

    valid, msg = validate_password(password)
    if valid:
        score += 1
        reasons.append("✅ Not common or trivial")
    else:
        reasons.append("❌ " + msg)

    return score, reasons

# -------------------------------
# Main GUI App
# -------------------------------
ctk.set_appearance_mode("dark")  
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Smart Password Manager")
app.geometry("700x500")

# Title
title_label = ctk.CTkLabel(app, text="🔐 Smart But Friendly Passwords", font=("Arial", 22, "bold"))
title_label.pack(pady=10)

# Entry Frame 
entry_frame = ctk.CTkFrame(app)
entry_frame.pack(pady=10)

password_var = ctk.StringVar()
password_entry = ctk.CTkEntry(entry_frame, textvariable=password_var, placeholder_text="Enter password", width=300, show="*")
password_entry.grid(row=0, column=0, padx=5)

# Toggle show/hide password
def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.configure(show="")
        show_button.configure(text="🙈 Hide")
    else:
        password_entry.configure(show="*")
        show_button.configure(text="👁️ Show")

show_button = ctk.CTkButton(entry_frame, text="👁️ Show", width=70, command=toggle_password)
show_button.grid(row=0, column=1, padx=5)

# Result label
result_label = ctk.CTkLabel(app, text="", font=("Arial", 14))
result_label.pack(pady=5)

# Strength progress bar
strength_bar = ctk.CTkProgressBar(app, width=300)
strength_bar.pack(pady=5)
strength_bar.set(0)

# Strength breakdown
breakdown_box = ctk.CTkTextbox(app, width=400, height=100)
breakdown_box.pack(pady=10)

# History box
history_label = ctk.CTkLabel(app, text="History:", font=("Arial", 14, "bold"))
history_label.pack()
history_box = ctk.CTkTextbox(app, width=400, height=80)
history_box.pack(pady=5)

# -------------------------------
# Functions
# -------------------------------
def check_password():
    pwd = password_var.get()
    score, reasons = password_strength(pwd)

    if score <= 2:
        strength_bar.set(0.3)
        result_label.configure(text="🔴 Weak", text_color="red")
    elif score == 3:
        strength_bar.set(0.6)
        result_label.configure(text="🟡 Moderate", text_color="orange")
    else:
        strength_bar.set(1.0)
        result_label.configure(text="🟢 Strong", text_color="green")

    # Update breakdown
    breakdown_box.delete("1.0", "end")
    for r in reasons:
        breakdown_box.insert("end", r + "\n")

    # Add to history
    history_box.insert("end", pwd + " → " + result_label.cget("text") + "\n")
    history_box.see("end")

def generate_and_fill():
    pwd = generate_password()
    password_var.set(pwd)
    check_password()

def copy_password():
    app.clipboard_clear()
    app.clipboard_append(password_var.get())
    result_label.configure(text="📋 Copied to clipboard!", text_color="blue")

def toggle_theme():
    if ctk.get_appearance_mode() == "Dark":
        ctk.set_appearance_mode("light")
    else:
        ctk.set_appearance_mode("dark")

# -------------------------------
# Buttons
# -------------------------------
btn_frame = ctk.CTkFrame(app)
btn_frame.pack(pady=10)

check_button = ctk.CTkButton(btn_frame, text="Check Password", command=check_password)
check_button.grid(row=0, column=0, padx=5)

gen_button = ctk.CTkButton(btn_frame, text="Generate Password", command=generate_and_fill)
gen_button.grid(row=0, column=1, padx=5)

copy_button = ctk.CTkButton(btn_frame, text="Copy", command=copy_password)
copy_button.grid(row=0, column=2, padx=5)

theme_button = ctk.CTkButton(btn_frame, text="🌞/🌙 Toggle Theme", command=toggle_theme)
theme_button.grid(row=0, column=3, padx=5)

# -------------------------------
# Run
# -------------------------------
app.mainloop()

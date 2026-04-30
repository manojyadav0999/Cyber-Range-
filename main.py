import tkinter as tk
import os
from datetime import datetime

BASE_DIR = os.path.join(os.getcwd(), "files")

# Window
root = tk.Tk()
root.title("Cyber Range Simulator")
root.geometry("700x500")
root.configure(bg="#1e1e2f")

attack_mode = tk.BooleanVar(value=False)
attack_count = 0

# Function to log activity
def log_event(message):
    time = datetime.now().strftime("%H:%M:%S")
    log_box.insert(tk.END, f"[{time}] {message}\n")
    log_box.see(tk.END)

# Toggle mode
def toggle_mode():
    if attack_mode.get():
        mode_label.config(text="⚔️ ATTACK MODE", fg="red")
    else:
        mode_label.config(text="🛡️ DEFENSE MODE", fg="lightgreen")

# Main function
def access_file():
    global attack_count
    user_input = entry.get()

    # DEFENSE MODE
    if not attack_mode.get():
        if user_input == "secret.txt":
            output_label.config(text="🚫 Access Denied!", fg="red")
            log_event("Blocked direct access to secret.txt")
            return

        if "../" in user_input:
            output_label.config(text="🛡️ Attack Blocked!", fg="orange")
            attack_count += 1
            counter_label.config(text=f"Attacks Detected: {attack_count}")
            log_event(f"Blocked traversal attempt: {user_input}")
            return

    # ATTACK MODE
    if "../" in user_input:
        attack_count += 1
        counter_label.config(text=f"Attacks Detected: {attack_count}")
        log_event(f"Traversal attack executed: {user_input}")

    file_path = os.path.join(BASE_DIR, user_input)

    try:
        with open(file_path, "r") as f:
            content = f.read()
            output_label.config(text="📂 File Content:\n" + content, fg="lightgreen")
            log_event(f"Accessed file: {user_input}")
    except FileNotFoundError:
        output_label.config(text="❌ File Not Found", fg="red")
        log_event(f"File not found: {user_input}")


# Title
tk.Label(root, text="Cyber Range - Attack & Defense Simulator",
         font=("Arial", 16, "bold"), bg="#1e1e2f", fg="white").pack(pady=10)

# Mode Label
mode_label = tk.Label(root, text="🛡️ DEFENSE MODE",
                      font=("Arial", 12, "bold"),
                      bg="#1e1e2f", fg="lightgreen")
mode_label.pack()

# Input Frame
frame = tk.Frame(root, bg="#2c2c3e", padx=20, pady=20)
frame.pack(pady=10)

tk.Label(frame, text="Enter File Name:",
         bg="#2c2c3e", fg="white", font=("Arial", 12)).pack()

entry = tk.Entry(frame, width=30, font=("Arial", 12))
entry.pack(pady=5)

tk.Button(frame, text="Access File", command=access_file,
          bg="#4CAF50", fg="white", font=("Arial", 11, "bold"),
          width=20).pack(pady=10)

# Toggle Button
tk.Checkbutton(root, text="Enable Attack Mode",
               variable=attack_mode,
               command=toggle_mode,
               bg="#1e1e2f", fg="white",
               selectcolor="#1e1e2f").pack()

# Counter
counter_label = tk.Label(root, text="Attacks Detected: 0",
                         bg="#1e1e2f", fg="orange",
                         font=("Arial", 11, "bold"))
counter_label.pack(pady=5)

# Output
output_label = tk.Label(root, text="", wraplength=600,
                        bg="#1e1e2f", fg="white",
                        font=("Arial", 11), justify="left")
output_label.pack(pady=10)

# Log Panel
tk.Label(root, text="Activity Log",
         bg="#1e1e2f", fg="white", font=("Arial", 12, "bold")).pack()

log_box = tk.Text(root, height=8, width=80,
                  bg="#111", fg="lightgreen")
log_box.pack(pady=5)

# Footer
tk.Label(root, text="Cyber Range Project | Manoj",
         bg="#1e1e2f", fg="gray").pack(side="bottom", pady=5)

root.mainloop()

import secrets
import string
import random
import argparse
import os
import tkinter as tk
from tkinter import messagebox

# ------------------ Core Password Generator ------------------
def secure_generate_password(name="User", year="2025", length=20):
    symbols = "!@#$%^&*()-_=+[]{}|;:,.<>?/\\"
    base = name[0].upper() + name[1:].lower()
    name_part = base.replace('a', '@').replace('e', '3').replace('o', '0').replace('i', '1')

    year_part = str(year)
    core_word = random.choice(["Unbr34k4bL3", "R3b3ll10n", "Str1v3", "D0m1nat3", "Shad0wL3g3nd"])
    fixed_core = f"{name_part}_{year_part}#{core_word}"

    if len(fixed_core) > length:
        # Trim the core word if needed
        overflow = len(fixed_core) - length
        trimmed_core = core_word[:-overflow] if overflow < len(core_word) else ''
        fixed_core = f"{name_part}_{year_part}#{trimmed_core}"

    elif len(fixed_core) < length:
        extras_len = length - len(fixed_core)
        all_chars = string.ascii_letters + string.digits + symbols
        extras = ''.join(secrets.choice(all_chars) for _ in range(extras_len))
        fixed_core += extras

    return fixed_core

# ------------------ File Export ------------------
def export_password(password, filename="passwords.txt"):
    with open(filename, "a") as file:
        file.write(password + "\n")

# ------------------ Command Line Interface ------------------
def cli():
    parser = argparse.ArgumentParser(description="Secure Password Generator with Filters")
    parser.add_argument("-n", "--name", type=str, required=True, help="Enter your name")
    parser.add_argument("-y", "--year", type=str, required=True, help="Enter a year")
    parser.add_argument("-l", "--length", type=int, default=20, help="Password length (18-20 recommended)")
    parser.add_argument("-c", "--count", type=int, default=1, help="Number of passwords to generate")
    args = parser.parse_args()

    for _ in range(args.count):
        password = secure_generate_password(args.name, args.year, args.length)
        print("Generated Password:", password)
        export_password(password)

# ------------------ GUI Interface ------------------
def gui():
    def generate_and_display():
        name = name_entry.get()
        year = year_entry.get()
        length = int(length_entry.get())
        count = int(count_entry.get())

        result_box.delete(0, tk.END)
        for _ in range(count):
            pw = secure_generate_password(name, year, length)
            result_box.insert(tk.END, pw)
            export_password(pw)

        messagebox.showinfo("Success", "Passwords generated & saved to passwords.txt")

    app = tk.Tk()
    app.title("🔐 Ultimate Password Generator")
    app.geometry("420x420")
    app.resizable(False, False)

    tk.Label(app, text="Name:").pack(pady=5)
    name_entry = tk.Entry(app)
    name_entry.pack()

    tk.Label(app, text="Year:").pack(pady=5)
    year_entry = tk.Entry(app)
    year_entry.pack()

    tk.Label(app, text="Password Length (18–20):").pack(pady=5)
    length_entry = tk.Entry(app)
    length_entry.insert(0, "20")
    length_entry.pack()

    tk.Label(app, text="Number of Passwords:").pack(pady=5)
    count_entry = tk.Entry(app)
    count_entry.insert(0, "1")
    count_entry.pack()

    tk.Button(app, text="Generate Passwords", command=generate_and_display, bg="green", fg="white").pack(pady=15)

    result_box = tk.Listbox(app, width=50)
    result_box.pack(pady=10)

    app.mainloop()

# ------------------ Main ------------------
if __name__ == "__main__":
    mode = input("Choose mode [cli/gui]: ").strip().lower()

    if mode == "cli":
        cli()
    elif mode == "gui":
        gui()
    else:
        print("Invalid mode selected. Choose either 'cli' or 'gui'.")
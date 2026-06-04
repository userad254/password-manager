"""
Password Manager - Professional GUI version
A tool to store and generate passwords securely in a JSON file.
"""

import os
import json
import tkinter as tk
from tkinter import messagebox
from random import randint, choice, shuffle
from typing import Optional
import pyperclip

# Constants
DEFAULT_EMAIL = "adamou00soumana@gmail.com"
DATA_FILE = "data.json"
ICON_PATH = os.path.join(os.path.dirname(__file__), "..", "assets", "icons", "logo.png")


class PasswordManager:
    """Main application class for the Password Manager."""

    def __init__(self, root: tk.Tk) -> None:
        """Initialize the application UI and settings."""
        self.root = root
        self.root.title("SecurePass - Password Manager")
        self.root.config(padx=50, pady=50)

        self._setup_ui()

    def _setup_ui(self) -> None:
        """Create and layout the UI components."""
        # Logo Canvas
        self.canvas = tk.Canvas(width=200, height=200, highlightthickness=0)
        try:
            self.logo_img = tk.PhotoImage(file=ICON_PATH)
            self.canvas.create_image(100, 100, image=self.logo_img)
        except tk.TclError:
            print(f"Warning: Logo not found at {ICON_PATH}")
            self.canvas.create_text(100, 100, text="LOGO", font=("Arial", 20, "bold"))
        self.canvas.grid(row=0, column=1)

        # Labels
        self.website_label = tk.Label(text="Website:")
        self.website_label.grid(row=1, column=0, sticky="E")
        self.email_label = tk.Label(text="Email/Username:")
        self.email_label.grid(row=2, column=0, sticky="E")
        self.password_label = tk.Label(text="Password:")
        self.password_label.grid(row=3, column=0, sticky="E")

        # Entries
        self.website_entry = tk.Entry(width=33)
        self.website_entry.focus()
        self.website_entry.grid(row=1, column=1)

        self.email_entry = tk.Entry(width=52)
        self.email_entry.insert(0, DEFAULT_EMAIL)
        self.email_entry.grid(row=2, column=1, columnspan=2, pady=5)

        self.password_entry = tk.Entry(width=33)
        self.password_entry.grid(row=3, column=1)

        # Buttons
        self.search_btn = tk.Button(text="Search", width=14, command=self.find_password)
        self.search_btn.grid(row=1, column=2, padx=5)

        self.generate_btn = tk.Button(text="Generate Password", width=14, command=self.generate_password)
        self.generate_btn.grid(row=3, column=2, padx=5)

        self.add_btn = tk.Button(text="Add", width=44, command=self.save)
        self.add_btn.grid(row=4, column=1, columnspan=2, pady=10)

    def generate_password(self) -> None:
        """Generate a random strong password and copy it to clipboard."""
        letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
        numbers = '0123456789'
        symbols = '!#$%&()*+'

        password_list = [choice(letters) for _ in range(randint(8, 10))]
        password_list += [choice(symbols) for _ in range(randint(2, 4))]
        password_list += [choice(numbers) for _ in range(randint(2, 4))]

        shuffle(password_list)
        password = "".join(password_list)

        self.password_entry.delete(0, tk.END)
        self.password_entry.insert(0, password)
        pyperclip.copy(password)

    def find_password(self) -> None:
        """Search for a website's details in the data file."""
        website = self.website_entry.get().title()
        if not website:
            messagebox.showwarning(title="Empty field", message="Please enter a website name to search.")
            return

        try:
            with open(DATA_FILE, "r") as data_file:
                data = json.load(data_file)
        except (FileNotFoundError, json.JSONDecodeError):
            messagebox.showerror(title="Error", message="No data file found or file is corrupted.")
        else:
            if website in data:
                email = data[website]["email"]
                password = data[website]["password"]
                messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
                pyperclip.copy(password)
            else:
                messagebox.showinfo(title="Not Found", message=f"No details for '{website}' exist.")

    def save(self) -> None:
        """Save the entered data into the JSON file."""
        website = self.website_entry.get().title()
        email = self.email_entry.get()
        password = self.password_entry.get()
        new_data = {
            website: {
                "email": email,
                "password": password,
            }
        }

        if len(website) == 0 or len(password) == 0:
            messagebox.showwarning(title="Oops", message="Please don't leave any fields empty!")
            return

        try:
            # Read existing data
            if os.path.exists(DATA_FILE):
                with open(DATA_FILE, "r") as data_file:
                    data = json.load(data_file)
            else:
                data = {}
            
            # Update data
            data.update(new_data)

            # Save updated data
            with open(DATA_FILE, "w") as data_file:
                json.dump(data, data_file, indent=4)

        except Exception as e:
            messagebox.showerror(title="Save Error", message=f"Could not save data: {e}")
        else:
            self.website_entry.delete(0, tk.END)
            self.password_entry.delete(0, tk.END)
            messagebox.showinfo(title="Success", message="Credentials saved successfully!")


if __name__ == "__main__":
    root_window = tk.Tk()
    app = PasswordManager(root_window)
    root_window.mainloop()

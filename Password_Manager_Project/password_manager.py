import tkinter as tk
from tkinter import messagebox
import json
import os
import secrets
import string
from cryptography.fernet import Fernet

# --- File Names ---
KEY_FILE = "secret.key"
DATA_FILE = "passwords.json"

# --- Encryption Setup ---
def load_or_generate_key():
    # If a key doesn't exist, create one and save it
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, 'wb') as f:
            f.write(key)
    else:
        # Otherwise, read the existing key
        with open(KEY_FILE, 'rb') as f:
            key = f.read()
    return Fernet(key)

fernet = load_or_generate_key()

# --- Core Logic ---
def generate_password():
    # Creates a super strong 16-character password
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(alphabet) for _ in range(16))

def save_password(service, username, password):
    data = load_data()
    # Encrypt the password before saving!
    encrypted_pw = fernet.encrypt(password.encode()).decode()
    data[service] = {"username": username, "password": encrypted_pw}
    
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def get_password(service):
    data = load_data()
    if service in data:
        # Decrypt the password when retrieving!
        decrypted_pw = fernet.decrypt(data[service]["password"].encode()).decode()
        return data[service]["username"], decrypted_pw
    return None, None

# --- User Interface (GUI) ---
def add_password():
    service = entry_service.get()
    username = entry_user.get()
    password = entry_pass.get()
    
    if not service or not password:
        messagebox.showerror("Error", "Service and Password are required!")
        return
        
    save_password(service, username, password)
    messagebox.showinfo("Success", f"Password saved securely for {service}!")
    clear_fields()

def retrieve_password():
    service = entry_service.get()
    username, password = get_password(service)
    
    if password:
        entry_user.delete(0, tk.END)
        entry_user.insert(0, username)
        entry_pass.delete(0, tk.END)
        entry_pass.insert(0, password)
    else:
        messagebox.showerror("Error", "No password found for that service.")

def fill_generated():
    entry_pass.delete(0, tk.END)
    entry_pass.insert(0, generate_password())

def clear_fields():
    entry_service.delete(0, tk.END)
    entry_user.delete(0, tk.END)
    entry_pass.delete(0, tk.END)

# --- Build the Window ---
root = tk.Tk()
root.title("Secure Password Manager")
root.geometry("350x300")
root.eval('tk::PlaceWindow . center') # Opens window in the middle of your screen

tk.Label(root, text="Service Name (e.g., Gmail):").pack(pady=(10,2))
entry_service = tk.Entry(root, width=40)
entry_service.pack()

tk.Label(root, text="Username / Email:").pack(pady=2)
entry_user = tk.Entry(root, width=40)
entry_user.pack()

tk.Label(root, text="Password:").pack(pady=2)
entry_pass = tk.Entry(root, width=40)
entry_pass.pack()

# Buttons
tk.Button(root, text="Generate Strong Password", command=fill_generated, bg="#4CAF50", fg="white").pack(pady=5)
tk.Button(root, text="Save Password", command=add_password, bg="#2196F3", fg="white", width=15).pack(side=tk.LEFT, padx=20)
tk.Button(root, text="Retrieve Password", command=retrieve_password, bg="#FF9800", fg="white", width=15).pack(side=tk.RIGHT, padx=20)

root.mainloop()
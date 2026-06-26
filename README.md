🔐 Python Password Manager
A secure, local desktop application built with Python and Tkinter. It allows users to generate cryptographically secure passwords, save them using advanced AES encryption, and retrieve them seamlessly.

✨ Features
Military-Grade Encryption: Uses the cryptography.fernet library to ensure no passwords are stored in plain text.
Strong Password Generator: One-click generation of 16-character alphanumeric passwords.
Graphical User Interface (GUI): Clean and intuitive desktop app built with Tkinter.
Local & Secure: Data never leaves your machine. Keys and passwords are stored in local files.
🛠️ Tech Stack
Language: Python 3.x
GUI Framework: Tkinter
Encryption: Cryptography (Fernet)
Data Storage: JSON
🚀 Getting Started
Prerequisites
Python 3.6+
cryptography library (pip install cryptography)
Execution
Clone the repository:
git clone https://github.com/Saikiran58ravula/password-manager.git
Navigate to the directory:
bash

cd password-manager
Install dependencies:
bash

pip install cryptography
Run the application:
bash

python password_manager.py
⚠️ Security Note
NEVER upload your secret.key or passwords.json files to a public repository. A .gitignore file should always be used to protect these.

📄 License
This project is open source and available under the MIT License.

Built with ❤️ by Saikiran58ravula

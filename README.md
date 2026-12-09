# 🔐 Python Password Manager

A simple and secure Password Manager built using Python. This application allows users to store, retrieve, and delete website credentials using encryption.

## 🚀 Features

- Create a master password.
- Securely encrypt stored credentials using Fernet encryption.
- Derive encryption keys using PBKDF2-HMAC-SHA256.
- Add website credentials (website, username, password).
- View saved website names.
- Retrieve stored usernames and passwords.
- Delete saved credentials.
- Store encrypted data locally in JSON format.
- Hide password input using Python's `getpass` module.

## 🛠️ Technologies Used

- Python 3
- Cryptography
- Fernet Encryption
- PBKDF2
- JSON
- Getpass

## 📁 Project Structure

```text
passwordmanager/
│
├── data/
│   └── vault.json
│
├── main.py
├── crypto_utils.py
├── storage.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd passwordmanager
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python main.py
```

## 💻 Application Menu

```text
========== PASSWORD MANAGER ==========

1. Add Password
2. View Saved Websites
3. Get Password
4. Delete Password
5. Exit
```

## 🔒 Security

- Passwords are encrypted using Fernet symmetric encryption.
- Encryption keys are derived using PBKDF2-HMAC-SHA256.
- A randomly generated salt is used for key derivation.
- The master password is not stored in the vault.
- Sensitive vault data is excluded from Git using `.gitignore`.

**Note:** This is a beginner-level educational project and is not yet intended for production use.

## 👨‍💻 Author

**Ashwath Narayanan**

GitHub: [Ashwathnar](https://github.com/Ashwathnar)

LinkedIn: [Ashwath Narayanan](https://linkedin.com/in/ashwathnarayanan2)

## 📌 Future Improvements

- Password generator.
- Update existing credentials.
- FastAPI integration.
- SQLite database integration.
- Web-based user interface.
- Automatic vault backup and recovery.

---

⭐ If you find this project useful, feel free to explore and improve it!
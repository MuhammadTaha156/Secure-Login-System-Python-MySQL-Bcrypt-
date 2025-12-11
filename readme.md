

# 🔐 Secure Login System (Python + MySQL + Bcrypt)

This project is a simple **Information Security Lab Practice** demonstrating how to build a secure user authentication system in Python using:

* **MySQL** for storing user data
* **bcrypt** for hashing passwords
* **Python** (`mysql.connector` & `bcrypt` modules)

The project includes:

✔ Secure user registration

✔ Password hashing using bcrypt

✔ User login with password verification

✔ Displaying stored users, hash values, and DB schema (for learning purposes)

---

## 🚀 Features

### 🔒 Password Hashing (bcrypt)

* Passwords are **never stored in plain text**.
* `bcrypt.hashpw()` is used to hash the password before saving.
* On login, `bcrypt.checkpw()` verifies the password securely.

### 🗄 MySQL Database Integration

* Table `users` is created automatically if it doesn’t exist.
* Each user record contains:

  * `id` — Primary Key
  * `username` — Unique username
  * `password_hash` — Bcrypt hashed password

### 📌 Functionalities

* **Register new users**
* **Login existing users**
* **View all saved users** (for lab/testing)
* **View database structure**

---

## 📦 Requirements

Install required modules:

```bash
pip install mysql-connector-python bcrypt
```

Make sure MySQL is installed and running.

---

## 🛠 Setup Instructions

1. Create a MySQL database named:

```
secure_users_db
```

2. Update your MySQL credentials in the script:

```python
host="localhost",
user="root",
password="****",
database="secure_users_db"
```

3. Run the Python program:

```bash
python main.py
```

4. Choose between **Register (R)** or **Login (L)**.

---

## 📂 Project Structure

```
Secure-Login-System/
│
├── main.py        # Python script for registration and login
└── README.md      # Project documentation
```

---

## 📸 How It Works (Flow)

### ✔ Registration

* User enters username + password
* Password is hashed with **bcrypt + salt**
* Data is saved in MySQL

### ✔ Login

* System fetches hash from DB
* Compares provided password using `checkpw()`
* Grants or denies access based on match

---

## 🧪 Example Database Output (for Lab)

```
1   taha   $2b$12$N3M...
2   ali    $2b$12$K8G...
```

---

## 🔮 Future Improvements (Optional)

* Add GUI (Tkinter / PyQt)
* Add password strength checking
* Add 2FA (Email / OTP)
* Use environment variables for DB credentials
* Add logging & audit trail

---

## 📜 License

This project is created for **Information Security Lab Practice**.
You are free to use, modify, and improve it.

# 📚 Library Management System

A command-line Library Management System built with Python that allows users to browse books, borrow and return books, manage personal collections, and perform administrative library operations.

## ✨ Features

### 👤 User Features

* 🔐 User authentication system
* 📖 View all available books
* 📚 Borrow books from the library
* ↩️ Return borrowed books
* 🗂️ View personal book collection
* 📄 Read book summaries directly in the terminal
* 🚪 Logout securely

### 🛠️ Admin Features

* 🔑 Admin login panel
* ➕ Add new books
* ❌ Remove books
* 📋 View complete library catalog
* 👥 View all registered users
* 👤 Create new users
* 🗑️ Remove users

### 💾 Data Management

* 📁 JSON-based storage
* 🔄 Automatic data persistence
* 📚 Library catalog management
* 👨‍💻 Local file-based database

## 📂 Project Structure

```text
Library-Management-System/
│
├── source/
│   ├── main.py
│   ├── admin.py
│   ├── user.py
│   ├── auth.py
│   └── storage.py
│
├── data/
│   ├── user.json
│   └── book.json
│
└── README.md
```

## 🚀 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/library-management-system.git
```

### 2️⃣ Navigate into the project

```bash
cd library-management-system
```

### 3️⃣ Run the application

```bash
python source/main.py
```

## 🔓 Demo Account

```text
Username: mike
Password: 123
```

## 👑 Admin Access

```text
Password: admin123
```

## 📚 Sample Books Included

* 📖 To Kill a Mockingbird — Harper Lee
* 📖 1984 — George Orwell

## 🧩 Technologies Used

* 🐍 Python 3
* 📄 JSON
* 🗃️ File Handling
* 🧱 Modular Programming

## 🎯 Future Improvements

* 🔒 Password hashing
* 🔍 Search books by title
* 🏷️ Book categories
* 📅 Due dates and fines
* 🗄️ SQLite database support
* 🖥️ GUI version with Tkinter
* ✅ Unit testing

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

## 📜 License

MIT License

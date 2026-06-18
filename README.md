
# 🥊 Boxing Training Tracker CLI

> A lightweight command-line application to manage and track boxing training sessions with persistent local storage.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📖 Overview

**Boxing Training Tracker CLI** is a Python-based command-line application designed to help athletes track and manage their boxing training sessions efficiently.

The application supports full CRUD functionality (Create, Read, Update, Delete) and stores session data locally using Python’s built-in `pickle` module for persistence.

This project demonstrates clean CLI design, structured data handling, and file-based storage management.

---

## ✨ Features

- ➕ Add new training sessions  
- 📋 View all sessions  
- 🔎 View a session by ID  
- ✏️ Update all fields or specific fields  
- ❌ Delete sessions  
- 🔢 Automatic ID management and renumbering  
- ✅ Input validation (date, numeric fields, intensity range)  
- 💾 Persistent storage using `.dat` file  

---

## 🗂 Project Structure

```
📁 boxing-tracker/
│
├── session.dat        # Auto-generated data file
├── tracker.py         # Main application script
└── README.md          # Project documentation
```

---

## 🧠 How It Works

- All session records are stored as Python dictionaries.
- Data is serialized using the `pickle` module.
- All sessions are stored in a single serialized file (session.dat) using pickle
- On each program start, data is loaded into memory.
- After any modification (add/update/delete), the file is rewritten to maintain consistency.

When a session is deleted:
- Remaining sessions are automatically renumbered.
- IDs remain sequential.

---

## 📦 Data Model

Each session contains:

```python
{
    "id": int,
    "date": "dd-mm-yyyy",
    "type": str,
    "duration": int,      # in minutes
    "note": str,
    "intensity": int      # 1–10
}
```

---

## 🚀 Getting Started

### ✅ Requirements

- Python 3.x
- No external dependencies

### ▶️ Run the Application

```bash
python tracker.py
```

---

## 🖥 Example Interface

```
============================================================
BOXING TRACKER
============================================================
1. Add a new session
2. View sessions
3. Update a session
4. Delete a session
5. Exit
============================================================
Choose an option (1-5):
```

---

## 🔐 Input Validation Rules

- 📅 Date must follow: `dd-mm-yyyy`
- 🔢 Duration must be a valid integer
- 💥 Intensity must be between **1 and 10**
- 🆔 IDs must be valid integers

---

## 🏗 Technical Concepts Demonstrated

This project highlights:

- File handling in Python
- Data serialization with `pickle`
- Dictionary-based data modeling
- CLI menu systems
- Defensive programming and input validation
- CRUD operations
- Exception handling
- Basic data integrity management

---

## 📈 Potential Improvements

- 📊 Add training statistics (total time, average intensity, etc.)
- 📁 Export sessions to CSV or JSON
- 🗓 Improved date validation using `datetime`
- 🔍 Search/filter by date or session type
- 👤 Multi-user support
- 🖥 Graphical User Interface (Tkinter / PyQt)
- 🌐 Web-based version (Flask / Django)
- 🗄 Replace pickle with SQLite database

---

## ⚠️ Notes

- The `.dat` file is binary and not human-readable.
- Deleting `session.dat` will permanently erase all stored sessions.
- This application is designed for local use only.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👤 Author

**Iyed**  
Computer Science Student  

---
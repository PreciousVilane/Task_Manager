# Task_Manager🗂️ Task Management System
📌 Project Overview

The Task Management System is a Python-based command-line application designed to help teams and individuals manage daily tasks efficiently. The program allows users to register accounts, assign tasks, track progress, generate reports, and view task statistics through a simple text-based interface.

This project demonstrates strong use of:

File handling
Functions and modular programming
Input validation
Error handling
User authentication
Data processing and reporting
Python date and time management

It is ideal for:

Beginner to intermediate Python developers
Portfolio projects for software engineering roles
Learning CRUD operations with text files
Understanding role-based access systems
🚀 Features

✅ User Login Authentication
✅ Admin-only User Registration
✅ Add New Tasks
✅ View All Tasks
✅ View Personal Tasks
✅ Edit Existing Tasks
✅ Mark Tasks as Completed
✅ Delete Tasks (Admin Only)
✅ Generate Task Reports
✅ Display User & Task Statistics
✅ Input Validation & Error Handling
✅ File-based Data Persistence

🛠️ Technologies Used
Python 3
File Handling (.txt files)
datetime module
os module
📂 Project Structure
task-manager/
│
├── task_manager.py
├── user.txt
├── tasks.txt
├── task_overview.txt
├── user_overview.txt
└── README.md
🔐 Default Admin Login
Username: admin
Password: adm1n

Ensure the admin account exists inside user.txt.

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone <your-repository-link>
2️⃣ Navigate Into the Project Folder
cd task-manager
3️⃣ Run the Program
python task_manager.py
🧾 File Descriptions
File	Purpose
task_manager.py	Main application file
user.txt	Stores usernames and passwords
tasks.txt	Stores all task records
task_overview.txt	Generated task statistics
user_overview.txt	Generated user statistics
📊 Report Generation

The system automatically generates:

Task completion statistics
Overdue task tracking
User productivity summaries
Percentage calculations for incomplete tasks

Reports are saved as:

task_overview.txt
user_overview.txt
🧠 Key Programming Concepts Demonstrated
Modular programming
Recursive input validation
Data persistence using files
Role-based permissions
Exception handling
Date formatting and validation
List processing and filtering
🔒 Admin Capabilities

Only the admin user can:

Register new users
Delete tasks
View completed tasks
Generate reports
Display statistics
📈 Future Improvements
GUI version using Tkinter or PyQt
Database integration with SQLite/MySQL
Password encryption
Task priority levels
Email notifications
Web-based version using Django or Flask
🐞 Error Handling

The program includes handling for:

Missing files
Invalid menu options
Incorrect date formats
Invalid usernames
Malformed task records
👨‍💻 Author

Developed by Precious
Aspiring Software Engineer passionate about building practical Python applications and improving problem-solving skills through real-world projects

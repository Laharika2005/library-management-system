# 📚 Library Management System – FastAPI

A backend **Library Management System** built using **FastAPI**, **MySQL**, and **JWT Authentication** with role-based access control.  
This project provides secure APIs for managing books, members, transactions, fines, and admin-controlled operations.

---

## 🚀 Features

- JWT-based authentication and login
- Role-based access control (Admin & User)
- Secure password hashing using bcrypt
- Book management (Add, View, Update, Delete)
- Member management
- Book issue and return workflow
- Overdue tracking and fine calculation
- Swagger UI for API testing and documentation

---

## 🛠 Tech Stack

- **Backend Framework:** FastAPI
- **Database:** MySQL
- **ORM:** SQLAlchemy
- **Authentication:** JWT (python-jose)
- **Password Hashing:** passlib + bcrypt
- **API Documentation:** Swagger UI

---

## 📂 Project Structure
library-management/
│
├── app/
│ ├── main.py
│ ├── database.py
│ ├── models/
│ ├── schemas/
│ ├── routers/
│ └── utils/
│
├── create_admin.py
├── requirements.txt
└── README.md
---

## ▶️ How to Run the Project

### 1️⃣ Open Project Folder
Open **PowerShell** and navigate to the project:
```powershell
cd C:\Users\ponna\Documents\library-management
2️⃣ Activate Virtual Environment
powershell
Copy code
venv\Scripts\activate
You should see:

scss
Copy code
(venv)
3️⃣ Start the FastAPI Server
powershell
Copy code
python -m uvicorn app.main:app --reload
If successful, you will see:

makefile
Copy code
INFO: Application startup complete.
4️⃣ Open Swagger UI
Open your browser and go to:

arduino
Copy code
http://127.0.0.1:8000/docs
🔐 Authentication & Testing (IMPORTANT)
Step 1: Login
Endpoint: POST /auth/login

Use the following credentials:

makefile
Copy code
Username: admin
Password: Laharika@123
Click Execute

Copy the access_token from the response

Step 2: Authorize in Swagger
Click Authorize (🔒 icon)

Paste token in this format:

php-template
Copy code
Bearer <access_token>
Click Authorize

Step 3: Test APIs
Now you can access:

Book APIs

Member APIs

Transactions & fines

Admin-only routes

👤 Default Admin Account
pgsql
Copy code
Username: admin
Password: Laharika@123
Role: admin
(Admin is created using create_admin.py)

✅ Project Status
✔ Database connected

✔ JWT authentication working

✔ Role-based access enforced

✔ APIs tested via Swagger

✔ Ready for evaluation and submission

📌 Author
Ponnana Laharika




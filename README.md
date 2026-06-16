# 🗳️ VoteGuard: A Secure Web-Based Online Voting and Election Management System

> **A secure, role-based online voting platform** built with Python Flask and SQLite — enabling admins to manage elections and voters to cast ballots with integrity.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0.3-black?logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-Educational-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

---

## 📝 Description

The **VoteGuard** is a full-stack web application designed to simulate a real-world digital election environment. Built as a 6th Semester Web Technology project, it provides a clean and secure interface for two types of users — **Administrators** and **Voters**.

- 🔒 **Admins** can set up elections from scratch: create voting positions (e.g., *President*, *Secretary*), add candidates with bios, and monitor live results — all from a dedicated admin dashboard.
- 🗳️ **Voters** can register, log in, and cast their votes for candidates across multiple positions. Each voter is strictly limited to **one vote per position**, enforced at both the application and database level.
- 📊 **Results** are tallied in real time and accessible to admins, showing candidates ranked by vote count for every position.

The system prioritizes **security** through hashed password storage, session-based authentication, and role-based access control — ensuring that only authorized users can access sensitive areas of the application.

---

## 🧠 Skills Involved

This project demonstrates the following technical and conceptual skills:

### 🐍 Backend Development
| Skill | Details |
|-------|---------|
| **Python Programming** | Core application logic, routing, and data handling |
| **Flask Framework** | Route definitions, request handling, flash messages, redirects |
| **RESTful Routing** | GET/POST routes following REST conventions |
| **Session Management** | Server-side sessions for user authentication state |
| **Role-Based Access Control** | Admin vs. Voter permission enforcement on every route |

### 🗄️ Database & SQL
| Skill | Details |
|-------|---------|
| **SQLite3** | Lightweight relational database management |
| **SQL DDL** | Schema design with `CREATE TABLE`, `DROP TABLE`, foreign keys |
| **SQL DML** | `SELECT`, `INSERT`, `UPDATE`, `DELETE` queries |
| **Database Constraints** | `UNIQUE`, `NOT NULL`, `DEFAULT`, `FOREIGN KEY`, cascade-style deletes |
| **Parameterized Queries** | Prevention of SQL injection using `?` placeholders |

### 🔐 Web Security
| Skill | Details |
|-------|---------|
| **Password Hashing** | `werkzeug.security` — PBKDF2-SHA256 hashing |
| **Authentication** | Login/logout with session-based identity verification |
| **Authorization** | Protecting routes by checking session role before serving content |
| **Vote Integrity** | DB-level `UNIQUE(user_id, position_id)` prevents duplicate votes |

### 🎨 Frontend & Templating
| Skill | Details |
|-------|---------|
| **Jinja2 Templating** | Dynamic HTML rendering, template inheritance (`layout.html`) |
| **HTML5** | Semantic structure, forms, tables, navigation |
| **Template Inheritance** | `{% extends %}` and `{% block %}` for DRY layouts |
| **Flash Messaging** | User feedback (success/danger/info) via Flask flash system |

### 🏗️ Software Engineering
| Skill | Details |
|-------|---------|
| **MVC Pattern** | Separation of routes (controller), templates (view), and DB (model) |
| **Modular Code Design** | Logical grouping of routes (auth, admin, voter, profile) |
| **Database Initialization Script** | `init_db.py` for reproducible DB setup |
| **Git Version Control** | Source tracking and collaboration via GitHub |
| **Virtual Environment** | Isolated dependency management with `venv` |

---

## 📸 Features

### 👤 Voter Features
- Register and log in securely with hashed passwords
- View all active election positions and their candidates
- Cast one vote per position (duplicate voting is prevented)
- Update profile name and change password

### 🛠️ Admin Features
- Manage other administrators (add/delete)
- Create and delete election positions
- Add and remove candidates with bios
- View live poll results sorted by vote count

---

## 🛠️ Tech Stack

| Layer        | Technology           |
|--------------|----------------------|
| Backend      | Python 3, Flask      |
| Database     | SQLite3              |
| Templating   | Jinja2 (HTML)        |
| Auth/Security| Werkzeug (Password Hashing) |
| Session Mgmt | Flask Sessions       |

---

## 📁 Project Structure

```
Project/
│
├── app.py               # Main Flask application (routes & logic)
├── schema.sql           # SQL schema for database initialization
├── init_db.py           # Script to initialize the database
├── database.db          # SQLite database file (auto-generated)
├── requirements.txt     # Python dependencies
│
└── templates/           # Jinja2 HTML templates
    ├── layout.html          # Base layout with navbar
    ├── login.html           # Login page
    ├── register.html        # Voter registration page
    ├── admin_dashboard.html # Admin home dashboard
    ├── voter_dashboard.html # Voter home with ballot
    ├── manage_admins.html   # Add/remove admins
    ├── manage_positions.html# Create/delete positions
    ├── manage_candidates.html# Add/remove candidates
    ├── poll_results.html    # Election results view
    └── profile.html         # User profile & password update
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.8 or higher
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/ankit8445singh/Online-Voting-System.git
cd Online-Voting-System
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:
- **Windows:** `venv\Scripts\activate`
- **macOS/Linux:** `source venv/bin/activate`

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the Database

```bash
python init_db.py
```

This will create `database.db` using the schema defined in `schema.sql`.

### 5. Run the Application

```bash
python app.py
```

The app will be available at: **http://localhost:5000**

---

## 🗄️ Database Schema

```
users
  ├── id (PK)
  ├── username (UNIQUE)
  ├── password (hashed)
  ├── role ('admin' | 'voter')
  ├── name
  └── has_voted

positions
  ├── id (PK)
  ├── title (UNIQUE)
  └── max_votes

candidates
  ├── id (PK)
  ├── name
  ├── position_id (FK → positions)
  └── bio

votes
  ├── id (PK)
  ├── user_id (FK → users)
  ├── candidate_id (FK → candidates)
  ├── position_id (FK → positions)
  └── UNIQUE(user_id, position_id)  ← prevents double voting
```

---

## 🔐 Security Features

- **Password Hashing**: All passwords are hashed using `werkzeug.security` (PBKDF2-SHA256) — never stored as plain text.
- **Session Management**: Flask sessions ensure only authenticated users can access protected routes.
- **Role-Based Access Control**: Admin routes are protected; voters cannot access admin pages.
- **One Vote Per Position**: Database-level `UNIQUE(user_id, position_id)` constraint enforces vote integrity.
- **Self-Delete Prevention**: Admins cannot delete their own account.

---

## 🌐 Application Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Redirects to login or dashboard |
| `/login` | GET, POST | User login |
| `/register` | GET, POST | Voter registration |
| `/logout` | GET | Logs out the current user |
| `/dashboard` | GET | Role-based dashboard |
| `/vote` | POST | Submit a vote (voters only) |
| `/profile` | GET, POST | View & update profile |
| `/admin/manage_admins` | GET, POST | Manage admin users |
| `/admin/delete_admin/<id>` | GET | Delete an admin |
| `/admin/manage_positions` | GET, POST | Manage election positions |
| `/admin/delete_position/<id>` | GET | Delete a position |
| `/admin/manage_candidates` | GET, POST | Manage candidates |
| `/admin/delete_candidate/<id>` | GET | Delete a candidate |
| `/admin/results` | GET | View poll results |

---

## 🚀 Usage Guide

### First-Time Setup
1. Initialize the database with `python init_db.py`
2. Manually insert the first admin user into the DB, or update `init_db.py` to seed one.
3. Log in as admin to manage positions, candidates, and further admins.

### Voting Flow
1. Voter registers at `/register`
2. Voter logs in and sees the ballot on the dashboard
3. Voter selects one candidate per position and submits
4. System prevents re-voting for the same position
5. Admin views live results at `/admin/results`

---

## 📦 Dependencies

```
Flask==3.0.3
Werkzeug==3.0.3
Jinja2==3.1.4
itsdangerous==2.2.0
blinker==1.8.2
click==8.1.7
colorama==0.4.6
MarkupSafe==2.1.5
```

---

## 📄 License

This project is developed for educational purposes as part of a Web Technology course project (6th Semester).

---

## 👨‍💻 Author

**Ankit Singh**  
GitHub: [@ankit8445singh](https://github.com/ankit8445singh)

\# Student Record Management System

A web-based Student Record Management System built using Python, Django, and SQLite.

## Project Overview

The Student Record Management System is a web-based application developed using Python, Django, and SQLite. It helps manage student records efficiently through a simple interface.

Users can add, view, update, search, and delete student records. The system also provides dashboard analytics, CSV export, and role-based access control.

## Features

- **Dashboard:** View total students and course statistics.
- **Student Management:** Add, view, update, and delete student records.
- **Search:** Find students using search functionality.
- **Pagination:** Display student records across multiple pages.
- **Student Details:** View individual student information.
- **CSV Export:** Download student records as a CSV file.
- **Authentication:** Secure login and logout functionality.
- **Role-Based Permissions:** Control access for different user roles.
- **Form Validation:** Validate student IDs, email addresses, phone numbers, and required fields.
- **Django Admin:** Manage users, groups, and permissions.

## Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Django
- **Database:** SQLite
- **Frontend:** HTML, CSS, Bootstrap
- **Authentication:** Django Authentication System
- **Version Control:** Git and GitHub
- **Environment Management:** python-dotenv

\## Installation

1\. Clone the repository:

&#x20;  git clone https://github.com/chhotukumarprasad777-dot/Student-Record-Management-System.git

## Screenshots

### Dashboard

![Student Management Dashboard](screenshots/dashboard.png)

### Student List

![Student List Page](screenshots/student-list.png)

### Login Page

![Login Page](screenshots/login.png)

2\. Open the project folder:

&#x20;  cd Student-Record-Management-System

3\. Install dependencies:

&#x20;  pip install -r requirements.txt

4\. Create a `.env` file in the project root and add:

&#x20;  SECRET\_KEY='your-own-secret-key'

5\. Apply migrations:

&#x20;  python manage.py migrate

6\. Create an admin account:

&#x20;  python manage.py createsuperuser

7\. Start the server:

&#x20;  python manage.py runserver

8\. Open in your browser:

&#x20;  http://127.0.0.1:8000/

\## Security

\- SECRET\_KEY is stored in an environment file.

\- Database and environment files are excluded from Git.

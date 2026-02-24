# 🚀 Django Web Application

This is a web application developed using **Django (Python)** and **HTML/CSS**.  
The project demonstrates backend development concepts including routing, templates, database handling, authentication, and CRUD operations.

---

## 📌 Project Overview

This project is built using the **Django Framework** and follows the **MVT (Model-View-Template)** architecture.

It handles:
- URL Routing
- Database Operations
- Template Rendering
- Admin Panel Management
- Static File Handling

---

## 🛠 Technologies Used

- Backend: Python (Django)
- Frontend: HTML, CSS
- Database: SQLite (Default Django Database)
- Version Control: Git & GitHub


## 📂 Project Structure

project_name/
│── manage.py
│
├── project_name/
│   │── __init__.py
│   │── settings.py
│   │── urls.py
│   │── wsgi.py
│
├── app_name/
│   │── models.py
│   │── views.py
│   │── urls.py
│   │── admin.py
│
├── templates/
├── static/
├── db.sqlite3
```

---

## ⚙️ How to Run This Project Locally

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/your-repository-name.git
cd your-repository-name
```

### 2️⃣ Install Django

If Django is not installed, install it using:

```bash
pip install django
```

### 3️⃣ Apply Migrations

```bash
python manage.py migrate
```

### 4️⃣ Run Development Server

```bash
python manage.py runserver
```

Now open your browser and go to:

```
http://127.0.0.1:8000/
```

---

## 🔐 Admin Panel (If Enabled)

To create a superuser:

```bash
python manage.py createsuperuser
```

Access the admin panel at:

```
http://127.0.0.1:8000/admin/
```

---

## 🌍 Deployment

This project can be deployed on platforms like:

- Render
- Railway
- PythonAnywhere

For production environments, use:

```
gunicorn project_name.wsgi
```

---

## 🎯 Key Features

- Django MVT Architecture
- CRUD Operations
- URL Routing
- Template Rendering
- Admin Panel Integration
- Static File Management
- Database Integration using SQLite

---

## 📚 Learning Outcomes

Through this project, I learned:

- Backend development using Django
- Handling HTTP request-response cycle
- Database design using models
- Template inheritance
- Authentication and authorization
- Git version control workflow

---

## 👨‍💻 Author

Ajay  
Computer Science Student  
Interested in Backend Development and Web Technologies 🚀

---

## 📄 License

This project is created for educational purposes.

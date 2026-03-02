# 🌴 Kerala Odyssey — Travel Booking Web Application

A full-stack Django web application designed to help travellers discover and book curated travel experiences across Kerala, India. The app provides a seamless booking experience with a luxury UI, an admin dashboard for managing records, and a contact page for enquiries.

---

## 📌 Project Overview

Planning a Kerala trip involves choosing the right destination, timing, and experience. This project implements a **Django-based Travel Booking System** that simplifies the process with an intuitive interface and a robust backend.

**Key Goals:**
- Allow users to browse and book trips to curated Kerala destinations.
- Provide an admin dashboard to manage and track all bookings.
- Demonstrate full-stack Django development with templates, models, views, and URL routing.

---

## ✨ Features

- **✅ Destination Browsing:** Explore Munnar, Alleppey, Thekkady, and Varkala with rich visuals.
- **✅ Trip Booking:** Book trips by entering name, destination, and travel date.
- **✅ Booking Confirmation:** Animated success page with a unique booking reference.
- **✅ Admin Dashboard:** View, search, and delete all bookings from a management console.
- **✅ Contact Page:** Send enquiries with an interactive contact form.
- **✅ Luxury UI:** Custom gold & teal theme with scroll animations and hover effects.

---

## 🛠️ Tech Stack

### **Backend**
* **Python 3** — Core programming language
* **Django 6** — Web framework for routing, views, and ORM
* **SQLite** — Default database for storing bookings

### **Frontend**
* **HTML5 & CSS3** — Structure and custom styling
* **Django Templates (Jinja2)** — Dynamic page rendering
* **Bootstrap 5** — Responsive layout components
* **Vanilla JavaScript** — Animations, scroll reveal, confetti effect

---

## 🧠 How the App Works

The application follows Django's **MVT (Model-View-Template)** architecture.

1. **Model:** The `Booking` model stores traveller name, destination, and date in SQLite via Django ORM.
2. **View:** Views handle GET/POST requests — rendering pages and saving form data.
3. **Template:** HTML templates extend a base layout and display dynamic data using Django template tags.
4. **URL Routing:** Clean URL patterns map each route to its corresponding view function.

---

## 📂 Project Structure

```text
django_app/
│
├── bookings/                  # Main Django app
│   ├── migrations/            # Database migration files
│   ├── templates/             # HTML template files
│   │   ├── base.html          # Base layout (navbar, footer)
│   │   ├── index.html         # Home page with destinations
│   │   ├── booking.html       # Trip booking form
│   │   ├── success.html       # Booking confirmation page
│   │   ├── admin_panel.html   # Admin dashboard
│   │   └── contact.html       # Contact enquiry form
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py              # Booking model definition
│   ├── tests.py
│   ├── urls.py                # App-level URL patterns
│   └── views.py               # View functions
│
├── kerala_odyssey/            # Django project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py            # Project configuration
│   ├── urls.py                # Root URL configuration
│   └── wsgi.py
│
├── .venv/                     # Virtual environment (DO NOT push)
├── .gitignore
├── manage.py                  # Django management script
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/strange221/kerala-odyssey-django.git
cd kerala-odyssey-django
```

### 2. Create a Virtual Environment
```bash
python -m venv .venv

# On Windows:
.venv\Scripts\Activate.ps1

# On Mac/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py migrate
```

### 5. Start the Server
```bash
python manage.py runserver
```

The app will be available at **http://127.0.0.1:8000/**

---

## 🗺️ Pages & Routes

| Route | Page | Description |
|-------|------|-------------|
| `/` | Home | Destination cards, testimonials, and CTA |
| `/booking/` | Book a Trip | Select destination and travel date |
| `/contact/` | Contact | Send an enquiry to the team |
| `/admin-panel/` | Admin Dashboard | View, search, and delete bookings |

---

## 📸 App Preview

> Home page with animated hero, destination grid, experience section, and traveller testimonials.

> Booking page with split-screen layout and destination radio cards.

> Admin dashboard with stat cards, searchable bookings table, and delete functionality.

---

## 👨‍💻 Author

**strange221**
- GitHub: [@strange221](https://github.com/strange221)
- Email: aharisankar2009@gmail.com

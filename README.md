# Kerala Odyssey — Django Travel Booking App

A Django web application for booking travel destinations in Kerala, India.

## Features
- Browse Kerala destinations (Munnar, Alleppey, Thekkady, Varkala)
- Book trips with name, destination, and date
- Admin dashboard to view, search and delete bookings
- Contact page with enquiry form
- Animated luxury UI with gold & teal theme

## Tech Stack
- Python 3 + Django 6
- SQLite Database
- Bootstrap 5 + Custom CSS
- Django Templates

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Run migrations:
   python manage.py migrate

3. Start the server:
   python manage.py runserver

4. Open browser: http://127.0.0.1:8000

## Pages
| Route | Description |
|-------|-------------|
| `/` | Home — destination listings |
| `/booking/` | Book a trip |
| `/contact/` | Contact form |
| `/admin-panel/` | Admin dashboard |
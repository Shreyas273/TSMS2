# TSMS2 — Tailoring Shop Management System

A Django web app for managing a tailoring shop: customers, body measurements, orders, and staff.

## Features

- **Authentication** — Register, login, logout, and a dashboard
- **Customers** — Add, view, edit, and delete customer records
- **Measurements** — Store trouser and suit measurements per customer
- **Orders** — Create and track orders (amount, paid, dates, completion status)
- **Staff** — Manage staff by role (Tailor, Counter, Security, Manager, Designer)

## Tech Stack

- Python / Django 5.1
- SQLite (default database)
- Django templates (HTML)

## Project Structure

```
TSMS2/
├── accounts/     # Auth & dashboard
├── customer/     # Customers & measurements
├── order/        # Orders
├── staff/        # Staff management
├── TSMS2/        # Project settings & URLs
└── manage.py
```

## Getting Started

### Prerequisites

- Python 3.10+ recommended
- pip

### Setup

```bash
# Clone the repository
git clone https://github.com/Shreyas273/TSMS2.git
cd TSMS2

# Create and activate a virtual environment (optional but recommended)
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

# Install Django
pip install django

# Apply migrations
python manage.py migrate

# Create an admin user (optional)
python manage.py createsuperuser

# Run the development server
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) — you will be redirected to the login page.

## Main Routes

| Area        | Path                         | Description              |
|-------------|------------------------------|--------------------------|
| Auth        | `/accounts/login/`           | Login                    |
| Auth        | `/accounts/register/`        | Register                 |
| Auth        | `/accounts/dashboard/`       | Dashboard                |
| Customers   | `/customer/view-customers/`  | List customers           |
| Customers   | `/customer/add-customer/`    | Add customer             |
| Orders      | `/order/view-orders/`        | List orders              |
| Orders      | `/order/add-order/`          | Add order                |
| Staff       | `/staff/`                    | Staff management         |
| Admin       | `/admin/`                    | Django admin             |

## Notes

- This project uses Django’s development settings (`DEBUG = True`) and a development `SECRET_KEY`. Do not use these settings as-is in production.
- The SQLite database file (`db.sqlite3`) is ignored by git; run migrations after cloning.

## License

This project is for educational / personal use.

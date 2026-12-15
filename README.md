# ShoppingHub — Django E-Commerce Web Application

**Uttaranchal University (CDOE) — MCA 4th Semester Project**

- **Student:** Ankush Kushwaha
- **Learner ID:** 2416010302
- **Program:** Master of Computer Applications (MCA), 4th Semester
- **Institution:** Uttaranchal University, Dehradun
- **Project Guide:** Harshit Srivastava, System Engineer, Tata Consultancy Services (TCS)

---

## Overview

**ShoppingHub** is a full-stack e-commerce web application built with **Django (Python)**, **Bootstrap 5**, and **SQLite**. It provides an end-to-end online shopping workflow including product browsing by category, keyword search, user registration and authentication, profile and shipping address management, shopping cart quantity controls, direct "Buy Now" and multi-item checkout, and order tracking.

## Key Features

- **Product Catalog & Search:** Categorized browsing (`Mobile`, `Laptop`, `Shoes`, `Top Wear`, `Bottom Wear`) and keyword search across title, brand, and description.
- **User Authentication:** Registration, login, logout, and password change backed by Django's authentication system and PBKDF2 password hashing.
- **Address Book:** Add, view, and delete multiple shipping addresses per customer.
- **Shopping Cart & Checkout:** Add to cart, increment/decrement quantities, remove items, calculate subtotal + flat shipping (Rs. 70), and place orders.
- **Order History:** View placed orders with timestamps, quantities, total cost, and fulfillment status (`Accepted`, `Packed`, `On The Way`, `Delivered`, `Cancel`).
- **Admin Dashboard:** Full Django Admin management for products, customers, carts, and orders.
- **Production-Ready Configuration:** Environment-driven `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `WhiteNoise` static file serving, `Gunicorn` WSGI entrypoint, `Procfile`, and `render.yaml`.

## Tech Stack

| Layer | Technology |
| --- | --- |
| Backend Framework | Django 4.2+ (Python 3.11) |
| Frontend | HTML5, CSS3, Bootstrap 5.3, Font Awesome 6, JavaScript |
| Database | SQLite (Development / Lightweight Production) |
| Static Files & Server | WhiteNoise, Gunicorn |
| Testing | Django `TestCase` & `Client` |

## Project Structure

```text
ShoppingHub_Project/
├── app/
│   ├── management/commands/seed_data.py   # Demo product seeder
│   ├── migrations/                        # Django database migrations
│   ├── static/app/                        # CSS and JS assets
│   ├── templates/app/                     # Bootstrap 5 HTML templates
│   ├── admin.py                           # Admin registrations
│   ├── forms.py                           # Auth & profile forms
│   ├── models.py                          # Customer, Product, Cart, OrderPlaced
│   ├── tests.py                           # Automated test suite
│   ├── urls.py                            # App URL routing
│   └── views.py                           # MVT views & business logic
├── docs/
│   ├── ARCHITECTURE.md                    # System architecture, ER & DFD diagrams
│   └── SECURITY_AND_TESTING.md            # Security measures & testing report
├── shoppinghub/
│   ├── settings.py                        # Environment-aware Django settings
│   ├── urls.py                            # Root URL configuration
│   └── wsgi.py                            # WSGI entrypoint
├── .env.example                           # Sample environment variables
├── .gitignore
├── Procfile                               # Gunicorn process file
├── build.sh                               # Build script for cloud deployment
├── manage.py
├── render.yaml                            # Render Blueprint deployment config
└── requirements.txt
```

## Local Setup & Running Live

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd ShoppingHub_Project
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations and seed sample products:**
   ```bash
   python manage.py migrate
   python manage.py seed_data
   ```

5. **Run automated tests:**
   ```bash
   python manage.py test
   ```

6. **Start the development server:**
   ```bash
   python manage.py runserver
   ```
   Open `http://127.0.0.1:8000/` in your browser.

## Cloud Deployment (Render)

The repository includes `render.yaml`, `build.sh`, and `Procfile` for one-click deployment on Render:
1. Push this repository to GitHub (`master` branch).
2. In Render, select **New + → Blueprint** and connect your GitHub repository.
3. Render automatically installs dependencies, runs `collectstatic`, applies migrations, seeds demo products, and starts `gunicorn shoppinghub.wsgi:application`.

## Documentation

- [System Architecture & Database Design](docs/ARCHITECTURE.md)
- [Security Measures & Testing](docs/SECURITY_AND_TESTING.md)

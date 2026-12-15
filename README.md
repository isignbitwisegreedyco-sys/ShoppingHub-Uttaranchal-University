# ShoppingHub — Django E-Commerce Web Application

**Uttaranchal University, Dehradun (CDOE) — MCA 4th Semester Project**

- **Student:** Ankush Kushwaha
- **Learner ID:** 2416010302
- **Program:** Master of Computer Applications (MCA), 4th Semester
- **Institution:** Uttaranchal University, Dehradun
- **Project Guide:** Harshit Srivastava, System Engineer, Tata Consultancy Services (TCS)

---

## Live Links & Public Access

- **GitHub Repository (`master`):** `isignbitwisegreedyco-sys/ShoppingHub-Uttaranchal-University`
- **Public Cloud Deployment (Render Blueprint):** `shoppinghub-uttaranchal` *(configured via `render.yaml` & `build.sh` — connect the GitHub repo in Render **New + → Blueprint** to go live publicly)*
- **Local Development Server:** Port `8001` (`python manage.py runserver 8001`)

---

## Overview

**ShoppingHub** is a full-stack e-commerce web application built with **Django (Python)**, **Bootstrap 5**, and **SQLite**. It delivers an end-to-end online shopping workflow including categorized product browsing, keyword search, user registration and authentication, shipping address management, shopping cart quantity controls, direct **Buy Now** and multi-item checkout, and order tracking.

## Skills, Languages & Tech Stack

| Layer | Languages / Technologies |
| --- | --- |
| **Backend & Logic** | Python 3.9 / 3.11, Django 4.2+ (MVT Architecture, Django ORM) |
| **Frontend & UI** | HTML5, CSS3, Bootstrap 5.3, Font Awesome 6, JavaScript (ES6+), Django Templates |
| **Database** | SQLite3 (with Django Migrations & `seed_data` management command) |
| **Production & Hosting** | Gunicorn, WhiteNoise, Render (`render.yaml`, `build.sh`, `Procfile`) |
| **Security & Testing** | Django Auth (PBKDF2), CSRF/XSS/SQLi protection, Django `TestCase` (`4/4` passing) |

## Key Features

- **Product Catalog & Search:** Categorized browsing (`Mobile`, `Laptop`, `Shoes`, `Top Wear`, `Bottom Wear`) and keyword search across title, brand, and description.
- **User Authentication:** Registration, login, logout, and password change backed by Django's authentication system.
- **Address Book:** Add, view, and delete multiple shipping addresses per customer.
- **Shopping Cart & Checkout:** Add to cart, increment/decrement quantities, remove items, calculate subtotal + flat shipping (Rs. 70), and place orders.
- **Order History:** View placed orders with timestamps, quantities, total cost, and fulfillment status (`Accepted`, `Packed`, `On The Way`, `Delivered`, `Cancel`).
- **Admin Dashboard:** Full Django Admin management for products, customers, carts, and orders.

## Project Structure

```text
ShoppingHub_Project/
├── app/
│   ├── management/commands/seed_data.py   # Demo product seeder
│   ├── migrations/                        # Django database migrations
│   ├── static/app/                        # CSS, JS, and product SVG assets
│   ├── templates/app/                     # Bootstrap 5 HTML templates
│   ├── admin.py                           # Admin registrations
│   ├── forms.py                           # Auth & profile forms
│   ├── models.py                          # Customer, Product, Cart, OrderPlaced
│   ├── tests.py                           # Automated test suite
│   ├── urls.py                            # App URL routing
│   └── views.py                           # MVT views & business logic
├── docs/
│   ├── PROJECT_REPORT.md                  # Full MCA project paper & feasibility/SRS
│   ├── ARCHITECTURE.md                    # System architecture, ER & sequence diagrams
│   └── SECURITY_AND_TESTING.md            # Security measures & testing report
├── shoppinghub/
│   ├── settings.py                        # Environment-aware Django settings
│   ├── urls.py                            # Root URL configuration
│   └── wsgi.py                            # WSGI entrypoint
├── .env.example                           # Sample environment variables
├── .gitignore
├── Procfile                               # Gunicorn process file
├── build.sh                               # Build script for Render deployment
├── manage.py
├── render.yaml                            # Render Blueprint deployment config
└── requirements.txt
```

## Local Setup & Running Live

```bash
git clone <your-repo-url>
cd ShoppingHub-Uttaranchal-University
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py test
python manage.py runserver 8001
```

## Public Cloud Deployment (Render)

1. Push the `master` branch to GitHub.
2. In your Render dashboard, click **New + → Blueprint**, and select **`isignbitwisegreedyco-sys/ShoppingHub-Uttaranchal-University`**.
3. Render automatically runs `./build.sh` (`pip install`, `collectstatic`, `migrate`, `seed_data`) and starts `gunicorn shoppinghub.wsgi:application`.

## Documentation

- [Complete MCA Project Report & Paper Details](docs/PROJECT_REPORT.md)
- [System Architecture & Database Design](docs/ARCHITECTURE.md)
- [Security Measures & Testing](docs/SECURITY_AND_TESTING.md)

# ShoppingHub — Complete Project Report & Paper Documentation

**Uttaranchal University, Dehradun — Centre for Distance and Online Education (CDOE)**  
**Master of Computer Applications (MCA) — 4th Semester Project**

- **Submitted By:** Ankush Kushwaha
- **Learner ID:** 2416010302
- **Project Guide:** Harshit Srivastava (System Engineer, Tata Consultancy Services — TCS)
- **Project Title:** ShoppingHub — Full-Stack E-Commerce Web Application
- **Repository:** `isignbitwisegreedyco-sys/ShoppingHub-Uttaranchal-University` (`master` branch)

---

## 1. Introduction & Objectives

### 1.1 Overview
**ShoppingHub** is a full-stack e-commerce web application engineered to empower small vendors, independent retailers, and online consumers with a fast, transparent, and accessible digital storefront. Unlike large marketplaces that impose steep commission fees (10%–40%) and rigid pricing rules, ShoppingHub provides a streamlined, modular Django platform with full control over product catalogs, pricing, and order fulfillment.

### 1.2 Core Objectives
- Deliver a responsive, mobile-friendly storefront across key retail categories (**Mobile**, **Laptop**, **Shoes**, **Top Wear**, **Bottom Wear**).
- Provide fast keyword search across product titles, brands, and descriptions.
- Implement secure user registration, login, logout, and password management using Django's authentication framework.
- Enable multi-address shipping management, persistent shopping cart operations, direct **Buy Now** checkout, and full **Order History** tracking.
- Maintain clean modular code with automated tests and one-click cloud deployment readiness.

### 1.3 Expected Impact
- **Empowering Small Businesses:** Lowers technical barriers to launching an online store.
- **Reducing Dependency on Giants:** Gives sellers autonomy over catalog, pricing, and customer relationships.
- **Enhanced Consumer Experience:** Clean product discovery, transparent discount pricing, and frictionless checkout.

---

## 2. Skills, Languages & Technology Stack

### 2.1 Programming Languages & Markup
- **Python 3.9 / 3.11:** Core backend programming language for models, views, forms, management commands, and automated tests.
- **HTML5 & Django Template Language (DTL):** Semantic page structure, template inheritance (`base.html`), reusable partials (`_product_card.html`), and CSRF-protected forms.
- **CSS3 & Bootstrap 5.3:** Responsive grid layouts, cards, navigation bar, hover transitions, and mobile-first styling (`app/static/app/css/style.css`).
- **JavaScript (ES6+):** Client-side interactivity and Bootstrap UI behavior (`app/static/app/js/myscript.js`).
- **SQL (SQLite3):** Relational database storage managed via Django ORM migrations.

### 2.2 Frameworks, Libraries & Tools
| Category | Technology / Tool | Purpose |
| --- | --- | --- |
| Backend Framework | Django 4.2+ | MVT architecture, ORM, auth, admin, CSRF/XSS protection |
| Image Handling | Pillow 10+ | Image field and media asset support |
| Production Server | Gunicorn | WSGI HTTP server for cloud deployment |
| Static File Serving | WhiteNoise | Compressed static asset serving in production |
| Version Control | Git & GitHub | Source control on `master` branch |
| Cloud Deployment | Render (`render.yaml`, `build.sh`, `Procfile`) | Automated build, migration, seeding, and live hosting |
| Testing | Django `TestCase` & `Client` | Automated route, search, auth, cart, and checkout tests |

---

## 3. System Analysis & Feasibility Study

### 3.1 Feasibility Study
- **Technical Feasibility:** Built on mature, open-source Python/Django tooling with zero licensing cost and minimal hardware footprint.
- **Operational Feasibility:** Intuitive navigation, single-command database seeding (`python manage.py seed_data`), and Django Admin panel for non-technical catalog management.
- **Economic Feasibility:** Zero-budget stack using open-source frameworks, SQLite, and free-tier cloud hosting (Render).

### 3.2 Software Requirement Specification (SRS)
- **Functional Requirements:**
  1. Product listing by category and keyword search (`?q=`).
  2. Product detail view with discounted vs. selling price comparison.
  3. User registration, login, logout, and password change.
  4. Customer shipping address CRUD (`ProfileView`, `address`, `delete_address`).
  5. Cart management (`add_to_cart`, `show_cart`, `plus_cart`, `minus_cart`, `remove_cart`).
  6. Checkout, direct **Buy Now**, and order placement (`OrderPlaced`).
- **Non-Functional Requirements:**
  - **Security:** PBKDF2-SHA256 password hashing, CSRF tokens, ORM SQL injection protection, and `@login_required` user-scoped data access.
  - **Performance:** Lightweight templates, static SVG product assets, and WhiteNoise caching.
  - **Maintainability:** Clean MVT separation across `models.py`, `views.py`, `forms.py`, `urls.py`, and `tests.py`.

### 3.3 Platform & Hardware Requirements
- **Minimum:** Dual-core CPU, 4 GB RAM, 80 GB storage, Python 3.9+.
- **Recommended:** Apple M1 / multi-core x64 CPU, 8 GB RAM, SSD storage, Python 3.11.

---

## 4. System Design & Code Modules

### 4.1 Modularization (`app/` & `shoppinghub/`)
- `shoppinghub/settings.py` — Environment-driven configuration (`DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`), WhiteNoise middleware, SQLite database, and static/media paths.
- `shoppinghub/urls.py` — Root URL routing (`/admin/` and `app.urls`).
- `app/models.py` — Relational models: `Customer`, `Product`, `Cart`, and `OrderPlaced`.
- `app/views.py` — Class-based (`ProductView`, `ProductDetailView`, `CustomerRegistrationView`, `ProfileView`) and function-based views with user ownership checks.
- `app/forms.py` — Styled `UserCreationForm`, `AuthenticationForm`, `PasswordChangeForm`, and `CustomerProfileForm`.
- `app/management/commands/seed_data.py` — Idempotent CLI seeder for 8 demo products across 5 categories.
- `app/tests.py` — End-to-end automated test suite.

### 4.2 Data Integrity & Constraints
- Foreign-key relationships (`on_delete=models.CASCADE`) link `Customer`, `Cart`, and `OrderPlaced` to Django's `User` and `Product` models.
- Choice constraints enforce valid Indian states (`STATE_CHOICES`), product categories (`CATEGORY_CHOICES`), and order fulfillment statuses (`STATUS_CHOICES`).

---

## 5. Testing & Security Summary

- **Automated Test Suite (`app/tests.py`):** Verifies all 9 public routes return HTTP `200`, keyword search (`?q=Pixel`), product detail rendering, and full authenticated cart-to-order checkout flow (`4/4` tests passing).
- **Security Controls:** CSRF middleware, template auto-escaping (XSS defense), parameterized ORM queries (SQLi defense), and environment-variable secret management.

---

## 6. Future Scope & Abbreviations

### 6.1 Future Enhancements
- Live payment gateway integration (Razorpay / Stripe webhooks).
- Multi-vendor seller dashboard with real-time sales analytics and demand forecasting.
- PostgreSQL database and Redis caching for high-concurrency scaling.
- AI-powered personalized product recommendations and automated support chatbot.

### 6.2 Abbreviations
- **MVT:** Model–View–Template
- **ORM:** Object–Relational Mapping
- **SRS:** Software Requirement Specification
- **CSRF:** Cross-Site Request Forgery
- **XSS:** Cross-Site Scripting
- **SQLi:** SQL Injection
- **WSGI:** Web Server Gateway Interface

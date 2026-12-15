# Security Measures & Testing Report

## 1. Security Measures

- **Authentication & Password Hashing:** Uses Django's built-in `User` model with PBKDF2-SHA256 password hashing and password validators (`UserAttributeSimilarityValidator`, `MinimumLengthValidator`).
- **CSRF Protection:** `CsrfViewMiddleware` enabled globally; all POST forms (registration, login, logout, profile, password change) include `{% csrf_token %}`.
- **SQL Injection Prevention:** All database operations use Django ORM parameterized queries (`filter`, `get_or_create`, `Q` objects) with zero raw SQL string interpolation.
- **Authorization & Object Ownership:** Sensitive views (`ProfileView`, `address`, `delete_address`, `add_to_cart`, `show_cart`, `checkout`, `payment_done`, `orders`) require `@login_required` and filter objects by `user=request.user` via `get_object_or_404`.
- **XSS Mitigation:** Django template auto-escaping is enabled by default for all rendered variables.
- **Environment-Based Configuration:** Production secrets (`DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`) are loaded from environment variables rather than hardcoded.

## 2. Automated Testing

The test suite in `app/tests.py` verifies:
1. **Public Route Availability:** Home, About Us, all 5 category pages, Login, and Registration return HTTP 200.
2. **Product Search:** Querying `?q=Pixel` filters and returns matching products.
3. **Product Detail View:** Rendering individual product pages with pricing and brand details.
4. **End-to-End Authenticated Checkout:** Logging in, adding a product to `Cart`, creating a `Customer` shipping address, loading `/checkout/`, completing `/paymentdone/`, verifying `Cart` is cleared, and verifying `OrderPlaced` is created.

Run the suite with:
```bash
python manage.py test
```

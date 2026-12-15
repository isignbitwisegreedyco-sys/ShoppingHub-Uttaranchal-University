# System Architecture & Database Design

## 1. Architectural Pattern (Django MVT)

ShoppingHub follows Django's **Model–View–Template (MVT)** architecture:

- **Models (`app/models.py`):** Define relational database schemas using Django ORM (`Customer`, `Product`, `Cart`, `OrderPlaced`) with foreign-key constraints to Django's built-in `User` model.
- **Views (`app/views.py`):** Handle HTTP requests, enforce authentication (`@login_required`), execute ORM queries, calculate totals, and pass context to templates.
- **Templates (`app/templates/app/`):** Render responsive Bootstrap 5 UI using template inheritance (`base.html`) and reusable partials (`_product_card.html`).

## 2. Entity-Relationship (ER) Diagram

```mermaid
erDiagram
    USER ||--o{ CUSTOMER : "has addresses"
    USER ||--o{ CART : "owns items"
    USER ||--o{ ORDER_PLACED : "places orders"
    PRODUCT ||--o{ CART : "added to"
    PRODUCT ||--o{ ORDER_PLACED : "ordered in"
    CUSTOMER ||--o{ ORDER_PLACED : "shipped to"

    USER {
        int id PK
        string username
        string email
        string password
    }
    CUSTOMER {
        int id PK
        int user_id FK
        string name
        string locality
        string city
        int zipcode
        string state
    }
    PRODUCT {
        int id PK
        string title
        float selling_price
        float discounted_price
        text description
        string brand
        string category
        url image_url
    }
    CART {
        int id PK
        int user_id FK
        int product_id FK
        int quantity
    }
    ORDER_PLACED {
        int id PK
        int user_id FK
        int customer_id FK
        int product_id FK
        int quantity
        datetime ordered_date
        string status
    }
```

## 3. Checkout & Order Placement Flow

```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant DjangoView as Django Views
    participant DB as SQLite / ORM

    User->>Browser: Click "Add to Cart"
    Browser->>DjangoView: GET /add-to-cart/?prod_id=1
    DjangoView->>DB: Cart.objects.get_or_create(user, product)
    DjangoView-->>Browser: Redirect to /cart/
    User->>Browser: Proceed to Checkout & Select Address
    Browser->>DjangoView: GET /paymentdone/?custid=1
    DjangoView->>DB: Create OrderPlaced records & clear Cart
    DjangoView-->>Browser: Redirect to /orders/
```

## 4. URL Routing Summary

| Route | View | Description |
| --- | --- | --- |
| `/` | `ProductView` | Home catalog & keyword search (`?q=...`) |
| `/product-detail/<pk>/` | `ProductDetailView` | Product details & cart check |
| `/mobile/`, `/laptop/`, `/shoes/`, `/topwear/`, `/bottomwear/` | `category_view` | Category-filtered product listings |
| `/add-to-cart/`, `/cart/`, `/pluscart/<pk>/`, `/minuscart/<pk>/`, `/removecart/<pk>/` | Cart views | Cart CRUD operations |
| `/buy/<pk>/`, `/checkout/`, `/paymentdone/`, `/paymentdones/<pk>/` | Checkout views | Direct buy & cart checkout |
| `/orders/` | `orders` | Customer order history |
| `/profile/`, `/address/`, `/deleteaddress/<pk>/` | Profile views | Shipping address management |
| `/registration/`, `/accounts/login/`, `/logout/`, `/passwordchange/` | Auth views | Account lifecycle |

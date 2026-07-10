# Fieldstock — Simple E-commerce Store (Django)

A basic e-commerce site: product catalog, product detail pages, session-based
shopping cart, checkout, order processing, and user registration/login.

## Stack

- **Backend:** Django 6 (Python)
- **Frontend:** Django templates + plain HTML/CSS/JS (no build step)
- **Database:** SQLite (default, zero config). Swap `DATABASES` in
  `ecommerce_project/settings.py` for Postgres/MySQL in production.

## Features

- Product listings by category, with search
- Product detail pages with stock tracking
- Session-based shopping cart (add / update qty / remove)
- Checkout flow that creates an `Order` + `OrderItem`s and decrements stock
- Order history page per user
- User registration and login/logout (Django auth)
- Django admin for managing categories, products, and orders

## Setup

```bash
# 1. Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply migrations (a SQLite db is already included with sample data,
#    but you can rebuild it from scratch if you prefer)
python manage.py migrate

# 4. (Optional) load sample categories/products
python manage.py seed_store

# 5. Create an admin user
python manage.py createsuperuser

# 6. Run the dev server
python manage.py runserver
```

Visit:
- `http://127.0.0.1:8000/` — the storefront
- `http://127.0.0.1:8000/admin/` — Django admin (manage products/orders)

## Project layout

```
ecommerce_project/
├── manage.py
├── ecommerce_project/        # project settings & root urls
└── store/                    # the e-commerce app
    ├── models.py             # Category, Product, Order, OrderItem
    ├── cart.py                # session-based Cart class
    ├── views.py               # listing, detail, cart, checkout, auth views
    ├── forms.py                # registration, checkout, add-to-cart forms
    ├── urls.py
    ├── admin.py
    ├── management/commands/seed_store.py
    ├── templates/store/       # all HTML templates
    └── static/store/          # style.css and script.js
```

## Notes / next steps for production

- Set `DEBUG = False`, add a real `SECRET_KEY` via environment variable, and
  set `ALLOWED_HOSTS`.
- Swap SQLite for Postgres.
- Add real payment processing (Stripe/PayPal) — checkout currently just
  records the order without taking payment.
- Serve static/media files via whitenoise or a CDN/S3 in production.

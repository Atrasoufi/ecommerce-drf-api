# Ecommerce DRF API

A Django REST Framework backend for an e-commerce application. The project is organized into focused Django apps and includes API endpoints for common commerce and content workflows.

## Features

- **Accounts:** user registration, profile, and address management.
- **Catalog:** products, categories, brands, reviews, and favorites.
- **Carts:** authenticated shopping-cart management.
- **Orders:** create orders from a cart, view orders, and cancel eligible orders.
- **Blog:** posts and comments, including moderation workflows.
- **Support:** FAQ and contact-message endpoints.
- **Authentication:** JWT access and refresh tokens with SimpleJWT.
- **API documentation:** OpenAPI schema, Swagger UI, and ReDoc via drf-spectacular.

## Main technologies

- Python and Django
- Django REST Framework
- SimpleJWT
- drf-spectacular
- django-filter
- SQLite for local development; PostgreSQL in production settings

## Run locally

1. Clone the repository and enter the project directory.
2. Create and activate a virtual environment, then install dependencies:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python3 -m pip install -r requirements.txt
   ```

   On Windows, activate the environment with `.venv\Scripts\Activate.ps1`.

3. Set the required environment variables. `DJANGO_SECRET_KEY` is required; `DEBUG` controls debug mode and defaults to `False` in the shared settings. For local development, set it to `True`:

   ```bash
   export DJANGO_SECRET_KEY='replace-with-a-local-secret-key'
   export DEBUG=True
   ```

   These variables can also be placed in a local `.env` file, which is read by the settings and ignored by Git. Do not commit real secrets. The default local database is `db.sqlite3`.

4. Apply database migrations and start the development server:

   ```bash
   python3 manage.py migrate
   python3 manage.py runserver
   ```

## Tests

Run the Django test suite from the project root:

```bash
python3 manage.py test
```

## API documentation

With the development server running:

- Swagger UI: [`/api/docs/`](http://127.0.0.1:8000/api/docs/)
- ReDoc: [`/api/redoc/`](http://127.0.0.1:8000/api/redoc/)
- OpenAPI schema: [`/api/schema/`](http://127.0.0.1:8000/api/schema/)

## Current limitations

- No real payment gateway or live payment processing is integrated. The order flow records a payment entry, but this is not a real transaction.
- Discounts are not applied when creating an order in this version.
- Shipping costs are not calculated; the current order flow uses zero shipping cost.


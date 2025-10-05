
# FreshSlice - Full Stack (Django)

This is a minimal **single-repo** full-stack app using **Django** (server-rendered templates + JSON API). It provides:
- List of products (cut fruit boxes)
- Ability to place orders (customer details saved)
- Admin interface to view customers and orders
- A simple web UI (no Node.js required)

---

## Requirements
- Python 3.8+
- pip

## Setup (local development)
1. Create and activate a virtual environment:
```bash
python -m venv venv
# Linux / macOS
source venv/bin/activate
# Windows (PowerShell)
venv\Scripts\Activate.ps1
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run migrations:
```bash
python manage.py migrate
```

4. Create a superuser (for admin access):
```bash
python manage.py createsuperuser
```

5. (Optional) Populate sample data:
```bash
python manage.py runscript setup_data
```

6. Run the dev server:
```bash
python manage.py runserver
```

7. Open in browser:
- Home / shop: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/  (login with superuser)
- Customer list (simple view): http://127.0.0.1:8000/customers/

---
## How it works (basic idea)
- Django renders the main HTML page and provides JSON endpoints under `/api/`.
- The frontend uses simple `fetch()` calls to get products and post new orders.
- Orders and customers are saved in SQLite (default) and can be seen via admin or `/customers/` page.

---
## Deploy notes (short)
- For production use, consider deploying to Render / Railway / DigitalOcean App Platform.
- Use PostgreSQL in production and set `DEBUG=False` and proper `ALLOWED_HOSTS`.
- Serve static files via a CDN or object storage + web server.


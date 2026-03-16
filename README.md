# Mini E-Commerce App

Full-stack product listing + cart app built with **Django REST Framework** (backend) and **React + Vite** (frontend).

## Tech Stack
- Backend: Django 4.2, Django REST Framework, SQLite
- Frontend: React 19, Vite, React Router, Axios

## Project Structure
```
task/
├── backend/          # Django project
│   ├── myapp/        # App with models, views, serializers
│   ├── seed.py       # Seeds 6 products
│   └── manage.py
└── froundend/
    └── e_commerce/   # React + Vite app
```

## API Endpoints
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/products/` | List all products |
| GET | `/api/cart/` | Get cart items |
| POST | `/api/cart/add/` | Add item `{ product_id }` |
| PATCH | `/api/cart/:id/update/` | Update quantity `{ quantity }` |
| DELETE | `/api/cart/:id/remove/` | Remove item |

## Setup & Run

### Backend
```bash
cd task/backend

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# Install dependencies
pip install django djangorestframework django-cors-headers

# Run migrations
python manage.py migrate

# Seed products
python seed.py

# Start server (runs on http://localhost:8000)
python manage.py runserver
```

### Frontend
```bash
cd task/froundend/e_commerce

npm install
npm run dev
# Runs on http://localhost:5173
```

Open **http://localhost:5173** in your browser.

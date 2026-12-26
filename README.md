# Home Décor & Household Essentials ERP System

A comprehensive ERP system for retail businesses selling home décor, kitchenware, household essentials, food storage containers, dining products, furniture, cleaning supplies, and gift items.

## Tech Stack

### Backend
- Django 4.2.7
- Django REST Framework
- SQLite Database
- Python 3.9+

### Frontend
- React 18
- Vite
- TailwindCSS
- Lucide Icons
- Recharts (for analytics)

## Project Structure

```
decoration/
├── backend/           # Django backend
│   ├── config/        # Django settings
│   ├── apps/          # Django apps
│   │   ├── users/     # User & Role Management
│   │   ├── products/  # Product Management
│   │   ├── inventory/ # Inventory Management
│   │   ├── sales/     # Sales & Purchases
│   │   ├── accounting/# Accounting & Finance
│   │   └── dashboard/ # Dashboard Analytics
│   └── media/         # Media files
└── frontend/          # React frontend
    ├── src/
    │   ├── components/
    │   ├── pages/
    │   ├── services/
    │   └── utils/
    └── public/
```

## Installation

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

## Features

### 1. Dashboard
- Sales analytics (daily, weekly, monthly, yearly)
- Revenue and profit overview
- Inventory summary with low-stock alerts
- Best-selling products
- Recent sales and purchases
- Customer statistics
- Employee performance
- Expense summary
- Interactive charts and graphs

### 2. User & Role Management
- Multiple roles: Super Admin, Branch Manager, Accountant, Cashier, Inventory Officer, Purchasing Officer, Storekeeper, Salesperson, HR Officer
- Custom permissions
- Activity logs
- Login history
- Two-factor authentication

### 3. Product Management
- Home Décor (wall art, mirrors, vases, etc.)
- Kitchenware (pots, pans, utensils, etc.)
- Food Storage & Containers
- Dining & Tableware
- Household Essentials
- Furniture
- Seasonal & Gift Items

### 4. Inventory Management
- Real-time stock tracking
- Warehouse management
- Low-stock alerts
- Stock transfers
- Purchase orders

### 5. Sales & Purchases
- POS system
- Invoice generation
- Purchase orders
- Supplier management
- Customer management

### 6. Accounting
- Expense tracking
- Revenue management
- Financial reports
- Tax management

## API Documentation

API endpoints will be available at `http://localhost:8000/api/` once the backend is running.

## License

Proprietary

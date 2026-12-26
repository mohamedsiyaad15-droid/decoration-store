# Setup Instructions

## Backend Setup

### 1. Create Virtual Environment
```bash
cd backend
python -m venv venv
```

### 2. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```
- Username: admin
- Email: admin@example.com
- Password: admin123

### 6. Seed Product Categories
```bash
python manage.py seed_categories
```

### 7. Run Development Server
```bash
python manage.py runserver
```

The backend will be available at `http://localhost:8000`

## Frontend Setup

### 1. Install Dependencies
```bash
cd frontend
npm install
```

### 2. Run Development Server
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## Default Login Credentials

- **Username:** admin
- **Password:** admin123

## Project Structure

```
decoration/
├── backend/
│   ├── apps/
│   │   ├── users/          # User & Role Management
│   │   ├── products/       # Product Management
│   │   ├── inventory/      # Inventory Management
│   │   ├── sales/          # Sales & Purchases
│   │   ├── accounting/     # Accounting & Finance
│   │   └── dashboard/      # Dashboard Analytics
│   ├── config/             # Django Settings
│   ├── media/              # Media Files
│   ├── manage.py
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── components/     # Reusable Components
    │   ├── pages/          # Page Components
    │   ├── contexts/       # React Contexts
    │   └── utils/          # Utility Functions
    └── package.json
```

## API Endpoints

### Authentication
- POST `/api/auth/login/` - Login
- POST `/api/auth/token/refresh/` - Refresh token
- GET `/api/auth/me/` - Get current user
- POST `/api/auth/me/change-password/` - Change password
- POST `/api/auth/me/enable-2fa/` - Enable 2FA
- POST `/api/auth/me/verify-2fa/` - Verify 2FA
- POST `/api/auth/me/disable-2fa/` - Disable 2FA

### Users
- GET `/api/auth/users/` - List users
- POST `/api/auth/users/` - Create user
- GET `/api/auth/users/{id}/` - Get user details
- PUT `/api/auth/users/{id}/` - Update user
- DELETE `/api/auth/users/{id}/` - Delete user

### Products
- GET `/api/products/` - List products
- POST `/api/products/` - Create product
- GET `/api/products/{id}/` - Get product details
- PUT `/api/products/{id}/` - Update product
- DELETE `/api/products/{id}/` - Delete product
- GET `/api/products/categories/` - List categories
- GET `/api/products/brands/` - List brands
- GET `/api/products/suppliers/` - List suppliers

### Inventory
- GET `/api/inventory/branches/` - List branches
- GET `/api/inventory/warehouses/` - List warehouses
- GET `/api/inventory/stocks/` - List stock levels
- GET `/api/inventory/transfers/` - List stock transfers
- GET `/api/inventory/adjustments/` - List stock adjustments

### Sales
- GET `/api/sales/customers/` - List customers
- GET `/api/sales/sales/` - List sales
- POST `/api/sales/sales/` - Create sale
- GET `/api/sales/purchase-orders/` - List purchase orders
- GET `/api/sales/returns/` - List returns

### Accounting
- GET `/api/accounting/accounts/` - List accounts
- GET `/api/accounting/transactions/` - List transactions
- GET `/api/accounting/expenses/` - List expenses
- GET `/api/accounting/revenues/` - List revenues
- GET `/api/accounting/budgets/` - List budgets

### Dashboard
- GET `/api/dashboard/stats/` - Dashboard statistics
- GET `/api/dashboard/sales-over-time/` - Sales over time chart data
- GET `/api/dashboard/top-products/` - Top selling products
- GET `/api/dashboard/recent-sales/` - Recent sales
- GET `/api/dashboard/low-stock/` - Low stock alerts
- GET `/api/dashboard/expense-summary/` - Expense summary
- GET `/api/dashboard/branch-performance/` - Branch performance

## Features Implemented

### 1. User & Role Management
- Multiple user roles (Super Admin, Branch Manager, Accountant, Cashier, etc.)
- Custom permissions
- Activity logs
- Login history
- Two-factor authentication (2FA)

### 2. Product Management
- 7 main categories with 60+ subcategories
- Comprehensive product attributes (SKU, barcode, pricing, dimensions, etc.)
- Brand and supplier management
- Image support (up to 4 images per product)
- Status management (Active/Inactive/Discontinued)

### 3. Inventory Management
- Multi-branch support
- Warehouse management
- Real-time stock tracking
- Low-stock alerts
- Stock transfers between warehouses
- Stock adjustments

### 4. Sales & Purchases
- Customer management
- Sales with multiple items
- Purchase orders
- Returns management
- Multiple payment methods
- Invoice generation

### 5. Accounting
- Chart of accounts
- Transaction management
- Expense tracking
- Revenue tracking
- Budget management
- Financial reports

### 6. Dashboard
- Sales analytics (daily, weekly, monthly, yearly)
- Revenue and profit overview
- Inventory summary with low-stock alerts
- Best-selling products
- Recent sales
- Customer statistics
- Employee performance
- Expense summary
- Interactive charts and graphs

## Development Notes

### Backend
- Django 4.2.7
- Django REST Framework
- SQLite database (can be switched to PostgreSQL for production)
- JWT authentication
- CORS enabled for frontend

### Frontend
- React 18
- Vite
- TailwindCSS
- Lucide Icons
- Recharts for analytics
- React Router for navigation
- Axios for API calls

## Security Considerations

For production deployment:
1. Change the SECRET_KEY in `.env`
2. Set `DEBUG=False`
3. Use a production database (PostgreSQL)
4. Configure proper ALLOWED_HOSTS
5. Enable HTTPS
6. Configure proper CORS settings
7. Use environment variables for sensitive data
8. Implement rate limiting
9. Add CSRF protection
10. Regular security updates

## License

Proprietary - All rights reserved

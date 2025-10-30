# SimpleFastCrud Test Project

This is a complete test project to demonstrate and test all features of SimpleFastCrud.

## Features Tested

- ✅ Basic CRUD operations (Create, Read, Update, Delete)
- ✅ Authentication and Authorization
- ✅ Multi-tenant data isolation
- ✅ Text search functionality
- ✅ Advanced filtering (eq, ne, lt, le, gt, ge, between)
- ✅ Date range filtering
- ✅ Pagination
- ✅ Relationship loading (eager loading)
- ✅ Combined filters

## Setup

1. Make sure you're in the test_project directory:
```bash
cd test_project
```

2. Seed the database with test data:
```bash
python seed_data.py
```

3. Start the server:
```bash
python -m uvicorn app.main:app --reload
```

4. Open your browser and go to:
- API Docs: http://localhost:8000/docs
- Root: http://localhost:8000/

## Running Tests

In a separate terminal, run the automated tests:
```bash
python test_api.py
```

## Test Authentication

Use these Authorization headers for testing:

- **Company 1 (Tech Corp)**: `Authorization: Bearer 1:100`
- **Company 2 (Retail Ltd)**: `Authorization: Bearer 2:200`
- **Company 3 (Services Inc)**: `Authorization: Bearer 3:300`

## API Endpoints

### Companies (No Auth Required)
- `GET /api/v1/companies` - List all companies
- `GET /api/v1/companies/{id}` - Get company by ID
- `POST /api/v1/companies` - Create company
- `PUT /api/v1/companies/{id}` - Update company
- `DELETE /api/v1/companies/{id}` - Delete company

### Users (Auth Required)
- `GET /api/v1/users` - List users (with search)
- `GET /api/v1/users/{id}` - Get user by ID
- `POST /api/v1/users` - Create user
- `PUT /api/v1/users/{id}` - Update user
- `DELETE /api/v1/users/{id}` - Delete user

### Products (Auth Required, Multi-Tenant)
- `GET /api/v1/products` - List products (filtered by company_id)
- `GET /api/v1/products/{id}` - Get product by ID
- `POST /api/v1/products` - Create product
- `PUT /api/v1/products/{id}` - Update product
- `DELETE /api/v1/products/{id}` - Delete product

**Filters:**
- `?search=keyword` - Search in product name
- `?category=electronics` - Filter by category
- `?price=100` - Max price (<=)
- `?stock=20` - Min stock (>=)
- `?is_active=true` - Filter by active status
- `?page=1&per_page=15` - Pagination

### Orders (Auth Required, Multi-Tenant)
- `GET /api/v1/orders` - List orders (filtered by company_id)
- `GET /api/v1/orders/{id}` - Get order by ID
- `POST /api/v1/orders` - Create order
- `PUT /api/v1/orders/{id}` - Update order
- `DELETE /api/v1/orders/{id}` - Delete order

**Filters:**
- `?search=customer` - Search in customer name
- `?status=completed` - Filter by status
- `?total=100` - Min total (>=)
- `?created_at_from=01-01-2024&created_at_to=31-12-2024` - Date range
- `?page=1&per_page=25` - Pagination

## Example API Calls

### 1. Get all products for Company 1
```bash
curl -X GET "http://localhost:8000/api/v1/products" \
  -H "Authorization: Bearer 1:100"
```

### 2. Search products by name
```bash
curl -X GET "http://localhost:8000/api/v1/products?search=laptop" \
  -H "Authorization: Bearer 1:100"
```

### 3. Filter products by category and max price
```bash
curl -X GET "http://localhost:8000/api/v1/products?category=electronics&price=100" \
  -H "Authorization: Bearer 1:100"
```

### 4. Create a new product (auto-assigns company_id)
```bash
curl -X POST "http://localhost:8000/api/v1/products" \
  -H "Authorization: Bearer 1:100" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "New Product",
    "description": "Test product",
    "price": 99.99,
    "stock": 10,
    "category": "test",
    "is_active": true
  }'
```

### 5. Get orders with date range and status filter
```bash
curl -X GET "http://localhost:8000/api/v1/orders?status=completed&created_at_from=01-01-2024&created_at_to=31-12-2024" \
  -H "Authorization: Bearer 1:100"
```

### 6. Pagination example
```bash
curl -X GET "http://localhost:8000/api/v1/products?page=1&per_page=5" \
  -H "Authorization: Bearer 1:100"
```

## Database Structure

### Companies
- id, name, domain
- **One-to-Many**: products, orders

### Products
- id, name, description, price, stock, category, is_active, company_id
- **Many-to-One**: company
- **One-to-Many**: orders

### Orders
- id, customer_name, quantity, total, status, created_at, product_id, company_id
- **Many-to-One**: product, company

### Users
- id, username, email, full_name, is_active

## Multi-Tenancy Testing

The system demonstrates perfect tenant isolation:

1. Company 1 can only see/modify their products and orders
2. Company 2 can only see/modify their products and orders
3. Company 3 can only see/modify their products and orders
4. Attempting to access another tenant's data returns 404

## Notes

- All responses follow the format: `{"data": {}, "message": "", "metadata": {}}`
- Date format for filters: DD-MM-YYYY
- Authentication is simplified for testing (in production use JWT/OAuth2)

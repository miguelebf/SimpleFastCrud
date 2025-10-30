from datetime import date
from fastapi import APIRouter, Depends, FastAPI
from .database import Base, engine, get_db
from .models import Company, Product, Order, User
from .auth import get_current_user
import sys
import os

# Add parent directory to path to import SimpleFastCrud
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from SimpleFastCrud import SimpleFastCrud

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI(
    title="SimpleFastCrud Test API",
    description="Testing all features of SimpleFastCrud package",
    version="1.0.0"
)

# Create API router
api_router = APIRouter(prefix="/api/v1")

# Initialize SimpleFastCrud
crud = SimpleFastCrud(api_router=api_router, get_db=get_db)

# ==================== Company CRUD (Basic - No Auth) ====================
crud.add(
    model=Company,
    pagination=True,
    steps=10
)

# ==================== User CRUD (With Auth, Search) ====================
crud.add(
    model=User,
    auth_dep=Depends(get_current_user),
    filter_query_search='username',  # Enable search on username
    pagination=True,
    steps=20
)

# ==================== Product CRUD (Full Features) ====================
crud.add(
    model=Product,
    auth_dep=Depends(get_current_user),
    filter_param='company_id',  # Multi-tenant filtering
    filter_query_search='name',  # Search by product name
    filter_fields={
        'category': {
            'comparison': 'eq',
            'type': 'string',
            'description': 'Filter by product category'
        },
        'price': {
            'comparison': 'le',
            'type': 'number',
            'description': 'Filter by maximum price'
        },
        'stock': {
            'comparison': 'ge',
            'type': 'number',
            'description': 'Filter by minimum stock'
        },
        'is_active': {
            'comparison': 'eq',
            'type': 'string',
            'description': 'Filter by active status'
        }
    },
    pagination=True,
    steps=15,
    relationship=True  # Include company relationship
)

# ==================== Order CRUD (Full Features with Date Range) ====================
crud.add(
    model=Order,
    auth_dep=Depends(get_current_user),
    filter_param='company_id',  # Multi-tenant filtering
    filter_query_search='customer_name',  # Search by customer name
    filter_fields={
        'status': {
            'comparison': 'eq',
            'type': 'string',
            'description': 'Filter by order status (pending, completed, cancelled)'
        },
        'total': {
            'comparison': 'ge',
            'type': 'number',
            'description': 'Filter by minimum order total'
        },
        'created_at': {
            'comparison': 'between',
            'type': 'date',
            'description': 'Filter by date range (format: DD-MM-YYYY)'
        }
    },
    pagination=True,
    steps=25,
    relationship=True  # Include product and company relationships
)

# Include router in app
app.include_router(api_router)


@app.get("/")
def root():
    """Root endpoint with API information"""
    return {
        "message": "SimpleFastCrud Test API",
        "docs": "/docs",
        "endpoints": {
            "companies": "/api/v1/companies (No auth required)",
            "users": "/api/v1/users (Auth required)",
            "products": "/api/v1/products (Auth required, Multi-tenant)",
            "orders": "/api/v1/orders (Auth required, Multi-tenant)"
        },
        "auth_info": {
            "header": "Authorization: Bearer company_id:user_id",
            "examples": [
                "Bearer 1:100 (User 100 from Company 1)",
                "Bearer 2:200 (User 200 from Company 2)"
            ]
        }
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

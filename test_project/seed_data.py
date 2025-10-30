"""
Script to populate the database with test data
"""
from datetime import date, timedelta
from app.database import SessionLocal, engine, Base
from app.models import Company, Product, Order, User

# Create tables
Base.metadata.create_all(bind=engine)

def seed_database():
    db = SessionLocal()

    try:
        # Check if data already exists
        if db.query(Company).count() > 0:
            print("Database already has data. Skipping seed.")
            return

        print("Seeding database with test data...")

        # Create Companies (for multi-tenant testing)
        company1 = Company(id=1, name="Tech Corp", domain="techcorp.com")
        company2 = Company(id=2, name="Retail Ltd", domain="retail.com")
        company3 = Company(id=3, name="Services Inc", domain="services.com")

        db.add_all([company1, company2, company3])
        db.commit()
        print("✓ Created 3 companies")

        # Create Users
        users = [
            User(username="john_doe", email="john@example.com", full_name="John Doe", is_active=True),
            User(username="jane_smith", email="jane@example.com", full_name="Jane Smith", is_active=True),
            User(username="bob_wilson", email="bob@example.com", full_name="Bob Wilson", is_active=False),
            User(username="alice_jones", email="alice@example.com", full_name="Alice Jones", is_active=True),
            User(username="charlie_brown", email="charlie@example.com", full_name="Charlie Brown", is_active=True),
        ]
        db.add_all(users)
        db.commit()
        print("✓ Created 5 users")

        # Create Products for Company 1 (Tech Corp)
        products_company1 = [
            Product(name="Laptop Pro", description="High-performance laptop", price=1299.99, stock=15, category="electronics", is_active=True, company_id=1),
            Product(name="Wireless Mouse", description="Ergonomic mouse", price=29.99, stock=50, category="electronics", is_active=True, company_id=1),
            Product(name="USB-C Cable", description="Fast charging cable", price=19.99, stock=100, category="accessories", is_active=True, company_id=1),
            Product(name="Monitor 27\"", description="4K display", price=399.99, stock=8, category="electronics", is_active=True, company_id=1),
            Product(name="Keyboard Mechanical", description="RGB keyboard", price=149.99, stock=20, category="electronics", is_active=True, company_id=1),
            Product(name="Webcam HD", description="1080p webcam", price=79.99, stock=30, category="electronics", is_active=False, company_id=1),
        ]

        # Create Products for Company 2 (Retail Ltd)
        products_company2 = [
            Product(name="Office Chair", description="Ergonomic chair", price=299.99, stock=12, category="furniture", is_active=True, company_id=2),
            Product(name="Desk Lamp", description="LED lamp", price=49.99, stock=25, category="furniture", is_active=True, company_id=2),
            Product(name="Notebook Set", description="Pack of 5 notebooks", price=15.99, stock=60, category="stationery", is_active=True, company_id=2),
            Product(name="Pen Set", description="Blue and black pens", price=9.99, stock=80, category="stationery", is_active=True, company_id=2),
            Product(name="Standing Desk", description="Adjustable height desk", price=599.99, stock=5, category="furniture", is_active=True, company_id=2),
        ]

        # Create Products for Company 3 (Services Inc)
        products_company3 = [
            Product(name="Consulting Hour", description="Professional consulting", price=150.00, stock=999, category="services", is_active=True, company_id=3),
            Product(name="Training Session", description="Technical training", price=500.00, stock=50, category="services", is_active=True, company_id=3),
            Product(name="Support Package", description="Monthly support", price=99.99, stock=100, category="services", is_active=True, company_id=3),
        ]

        all_products = products_company1 + products_company2 + products_company3
        db.add_all(all_products)
        db.commit()
        print(f"✓ Created {len(all_products)} products across 3 companies")

        # Create Orders
        today = date.today()
        orders = [
            # Company 1 orders
            Order(customer_name="John Customer", quantity=1, total=1299.99, status="completed", created_at=today - timedelta(days=30), product_id=1, company_id=1),
            Order(customer_name="Mary Buyer", quantity=2, total=59.98, status="completed", created_at=today - timedelta(days=25), product_id=2, company_id=1),
            Order(customer_name="Steve Jobs", quantity=5, total=99.95, status="pending", created_at=today - timedelta(days=20), product_id=3, company_id=1),
            Order(customer_name="Bill Gates", quantity=1, total=399.99, status="completed", created_at=today - timedelta(days=15), product_id=4, company_id=1),
            Order(customer_name="Tim Cook", quantity=3, total=449.97, status="pending", created_at=today - timedelta(days=10), product_id=5, company_id=1),
            Order(customer_name="Elon Musk", quantity=2, total=159.98, status="cancelled", created_at=today - timedelta(days=5), product_id=6, company_id=1),
            Order(customer_name="Jeff Bezos", quantity=1, total=1299.99, status="completed", created_at=today, product_id=1, company_id=1),

            # Company 2 orders
            Order(customer_name="Alice Wonder", quantity=2, total=599.98, status="completed", created_at=today - timedelta(days=28), product_id=7, company_id=2),
            Order(customer_name="Bob Builder", quantity=3, total=149.97, status="completed", created_at=today - timedelta(days=22), product_id=8, company_id=2),
            Order(customer_name="Carol Singer", quantity=10, total=159.90, status="pending", created_at=today - timedelta(days=18), product_id=9, company_id=2),
            Order(customer_name="David Writer", quantity=5, total=49.95, status="completed", created_at=today - timedelta(days=12), product_id=10, company_id=2),
            Order(customer_name="Eve Hacker", quantity=1, total=599.99, status="pending", created_at=today - timedelta(days=7), product_id=11, company_id=2),
            Order(customer_name="Frank Developer", quantity=2, total=599.98, status="cancelled", created_at=today - timedelta(days=3), product_id=7, company_id=2),

            # Company 3 orders
            Order(customer_name="Grace Startup", quantity=10, total=1500.00, status="completed", created_at=today - timedelta(days=35), product_id=12, company_id=3),
            Order(customer_name="Henry Enterprise", quantity=5, total=2500.00, status="completed", created_at=today - timedelta(days=14), product_id=13, company_id=3),
            Order(customer_name="Iris Company", quantity=12, total=1199.88, status="pending", created_at=today - timedelta(days=6), product_id=14, company_id=3),
            Order(customer_name="Jack Business", quantity=3, total=450.00, status="completed", created_at=today - timedelta(days=2), product_id=12, company_id=3),
        ]

        db.add_all(orders)
        db.commit()
        print(f"✓ Created {len(orders)} orders")

        print("\n" + "="*60)
        print("DATABASE SEEDED SUCCESSFULLY!")
        print("="*60)
        print("\nTest Credentials:")
        print("  Company 1 (Tech Corp):   Authorization: Bearer 1:100")
        print("  Company 2 (Retail Ltd):  Authorization: Bearer 2:200")
        print("  Company 3 (Services Inc): Authorization: Bearer 3:300")
        print("\nEndpoints:")
        print("  Companies: http://localhost:8000/api/v1/companies")
        print("  Users:     http://localhost:8000/api/v1/users")
        print("  Products:  http://localhost:8000/api/v1/products")
        print("  Orders:    http://localhost:8000/api/v1/orders")
        print("\nDocs: http://localhost:8000/docs")
        print("="*60)

    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()

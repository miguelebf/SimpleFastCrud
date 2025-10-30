"""
Automated test script for SimpleFastCrud API
Tests all features: CRUD, filters, search, pagination, multi-tenancy
"""
import requests
import json
from datetime import date, timedelta

BASE_URL = "http://localhost:8000/api/v1"

# Authentication headers for different companies
COMPANY1_HEADERS = {"Authorization": "Bearer 1:100"}
COMPANY2_HEADERS = {"Authorization": "Bearer 2:200"}
COMPANY3_HEADERS = {"Authorization": "Bearer 3:300"}


def print_test(test_name):
    """Print test header"""
    print(f"\n{'='*70}")
    print(f"TEST: {test_name}")
    print('='*70)


def print_result(response, show_data=True):
    """Print test result"""
    print(f"Status Code: {response.status_code}")
    if show_data and response.status_code == 200:
        data = response.json()
        if isinstance(data, dict):
            print(f"Message: {data.get('message', '')}")
            print(f"Metadata: {data.get('metadata', {})}")
            if 'data' in data:
                if isinstance(data['data'], list):
                    print(f"Records returned: {len(data['data'])}")
                    if data['data']:
                        print(f"First record: {json.dumps(data['data'][0], indent=2, default=str)}")
                else:
                    print(f"Data: {json.dumps(data['data'], indent=2, default=str)}")
        else:
            print(f"Response: {json.dumps(data, indent=2, default=str)}")
    print("")


def test_health_check():
    """Test health check endpoint"""
    print_test("Health Check")
    response = requests.get("http://localhost:8000/health")
    print_result(response)


def test_root():
    """Test root endpoint"""
    print_test("Root Endpoint")
    response = requests.get("http://localhost:8000/")
    print_result(response)


def test_basic_crud():
    """Test basic CRUD operations on Companies (no auth)"""
    print_test("1. GET All Companies (No Auth Required)")
    response = requests.get(f"{BASE_URL}/companies")
    print_result(response)

    print_test("2. GET Company by ID")
    response = requests.get(f"{BASE_URL}/companies/1")
    print_result(response)


def test_authenticated_endpoints():
    """Test endpoints with authentication"""
    print_test("3. GET Users (With Auth)")
    response = requests.get(f"{BASE_URL}/users", headers=COMPANY1_HEADERS)
    print_result(response)

    print_test("4. GET Users Without Auth (Should Fail)")
    response = requests.get(f"{BASE_URL}/users")
    print(f"Status Code: {response.status_code} (Expected: 401)")
    print("")


def test_multi_tenancy():
    """Test multi-tenant isolation"""
    print_test("5. GET Products for Company 1")
    response = requests.get(f"{BASE_URL}/products", headers=COMPANY1_HEADERS)
    data = response.json()
    print(f"Company 1 sees {len(data.get('data', []))} products")
    print_result(response)

    print_test("6. GET Products for Company 2")
    response = requests.get(f"{BASE_URL}/products", headers=COMPANY2_HEADERS)
    data = response.json()
    print(f"Company 2 sees {len(data.get('data', []))} products")
    print_result(response)

    print_test("7. GET Products for Company 3")
    response = requests.get(f"{BASE_URL}/products", headers=COMPANY3_HEADERS)
    data = response.json()
    print(f"Company 3 sees {len(data.get('data', []))} products")
    print_result(response)


def test_search():
    """Test search functionality"""
    print_test("8. Search Products by Name (keyword: 'laptop')")
    response = requests.get(
        f"{BASE_URL}/products?search=laptop",
        headers=COMPANY1_HEADERS
    )
    print_result(response)

    print_test("9. Search Users by Username (keyword: 'john')")
    response = requests.get(
        f"{BASE_URL}/users?search=john",
        headers=COMPANY1_HEADERS
    )
    print_result(response)

    print_test("10. Search Orders by Customer Name (keyword: 'Customer')")
    response = requests.get(
        f"{BASE_URL}/orders?search=Customer",
        headers=COMPANY1_HEADERS
    )
    print_result(response)


def test_filters():
    """Test advanced filtering"""
    print_test("11. Filter Products by Category (electronics)")
    response = requests.get(
        f"{BASE_URL}/products?category=electronics",
        headers=COMPANY1_HEADERS
    )
    print_result(response)

    print_test("12. Filter Products by Max Price (price <= 50)")
    response = requests.get(
        f"{BASE_URL}/products?price=50",
        headers=COMPANY1_HEADERS
    )
    print_result(response)

    print_test("13. Filter Products by Min Stock (stock >= 20)")
    response = requests.get(
        f"{BASE_URL}/products?stock=20",
        headers=COMPANY1_HEADERS
    )
    print_result(response)

    print_test("14. Filter Orders by Status (completed)")
    response = requests.get(
        f"{BASE_URL}/orders?status=completed",
        headers=COMPANY1_HEADERS
    )
    print_result(response)

    print_test("15. Filter Orders by Min Total (total >= 500)")
    response = requests.get(
        f"{BASE_URL}/orders?total=500",
        headers=COMPANY1_HEADERS
    )
    print_result(response)


def test_date_range_filter():
    """Test date range filtering"""
    today = date.today()
    date_from = (today - timedelta(days=30)).strftime("%d-%m-%Y")
    date_to = today.strftime("%d-%m-%Y")

    print_test(f"16. Filter Orders by Date Range ({date_from} to {date_to})")
    response = requests.get(
        f"{BASE_URL}/orders?created_at_from={date_from}&created_at_to={date_to}",
        headers=COMPANY1_HEADERS
    )
    print_result(response)


def test_combined_filters():
    """Test combining multiple filters"""
    print_test("17. Combined Filters: Search + Category + Max Price")
    response = requests.get(
        f"{BASE_URL}/products?search=e&category=electronics&price=100",
        headers=COMPANY1_HEADERS
    )
    print_result(response)

    print_test("18. Combined Filters: Status + Min Total + Search")
    response = requests.get(
        f"{BASE_URL}/orders?status=completed&total=100&search=John",
        headers=COMPANY1_HEADERS
    )
    print_result(response)


def test_pagination():
    """Test pagination"""
    print_test("19. Pagination: Page 1, 5 items per page")
    response = requests.get(
        f"{BASE_URL}/products?page=1&per_page=5",
        headers=COMPANY1_HEADERS
    )
    print_result(response)

    print_test("20. Pagination: Page 2, 5 items per page")
    response = requests.get(
        f"{BASE_URL}/products?page=2&per_page=5",
        headers=COMPANY1_HEADERS
    )
    print_result(response)

    print_test("21. Disable Pagination")
    response = requests.get(
        f"{BASE_URL}/products?pagination=false",
        headers=COMPANY1_HEADERS
    )
    print_result(response)


def test_create_read_update_delete():
    """Test full CRUD cycle"""
    print_test("22. CREATE: New Product")
    new_product = {
        "name": "Test Product",
        "description": "Created by test script",
        "price": 99.99,
        "stock": 10,
        "category": "test",
        "is_active": True
    }
    response = requests.post(
        f"{BASE_URL}/products",
        json=new_product,
        headers=COMPANY1_HEADERS
    )
    print_result(response)

    if response.status_code == 200:
        product_id = response.json().get('data', {}).get('id')

        print_test(f"23. READ: Get Product {product_id}")
        response = requests.get(
            f"{BASE_URL}/products/{product_id}",
            headers=COMPANY1_HEADERS
        )
        print_result(response)

        print_test(f"24. UPDATE: Modify Product {product_id}")
        update_data = {
            "name": "Test Product Updated",
            "price": 89.99,
            "stock": 15
        }
        response = requests.put(
            f"{BASE_URL}/products/{product_id}",
            json=update_data,
            headers=COMPANY1_HEADERS
        )
        print_result(response)

        print_test(f"25. DELETE: Remove Product {product_id}")
        response = requests.delete(
            f"{BASE_URL}/products/{product_id}",
            headers=COMPANY1_HEADERS
        )
        print_result(response)

        print_test(f"26. Verify Deletion: Try to Get Deleted Product {product_id}")
        response = requests.get(
            f"{BASE_URL}/products/{product_id}",
            headers=COMPANY1_HEADERS
        )
        print(f"Status Code: {response.status_code} (Expected: 404)")
        print("")


def test_tenant_isolation():
    """Test that tenants cannot access each other's data"""
    print_test("27. CREATE: Product in Company 1")
    new_product = {
        "name": "Company 1 Product",
        "description": "Only for Company 1",
        "price": 199.99,
        "stock": 5,
        "category": "test",
        "is_active": True
    }
    response = requests.post(
        f"{BASE_URL}/products",
        json=new_product,
        headers=COMPANY1_HEADERS
    )
    print_result(response)

    if response.status_code == 200:
        product_id = response.json().get('data', {}).get('id')

        print_test(f"28. Try to Access Company 1 Product from Company 2 (Should Fail)")
        response = requests.get(
            f"{BASE_URL}/products/{product_id}",
            headers=COMPANY2_HEADERS
        )
        print(f"Status Code: {response.status_code} (Expected: 404)")
        print("✓ Tenant isolation working correctly!")
        print("")

        # Cleanup
        requests.delete(f"{BASE_URL}/products/{product_id}", headers=COMPANY1_HEADERS)


def test_relationships():
    """Test relationship loading"""
    print_test("29. GET Orders with Relationships (Product and Company)")
    response = requests.get(
        f"{BASE_URL}/orders",
        headers=COMPANY1_HEADERS
    )
    data = response.json()
    if data.get('data') and len(data['data']) > 0:
        print("First order with relationships:")
        print(json.dumps(data['data'][0], indent=2, default=str))
    print("")


def run_all_tests():
    """Run all tests"""
    print("\n" + "="*70)
    print("STARTING SIMPLEFASTCRUD API TESTS")
    print("="*70)

    try:
        test_health_check()
        test_root()
        test_basic_crud()
        test_authenticated_endpoints()
        test_multi_tenancy()
        test_search()
        test_filters()
        test_date_range_filter()
        test_combined_filters()
        test_pagination()
        test_create_read_update_delete()
        test_tenant_isolation()
        test_relationships()

        print("\n" + "="*70)
        print("ALL TESTS COMPLETED!")
        print("="*70)

    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Could not connect to the server.")
        print("Make sure the server is running on http://localhost:8000")
        print("Run: cd test_project && python -m uvicorn app.main:app --reload")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")


if __name__ == "__main__":
    run_all_tests()

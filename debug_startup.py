#!/usr/bin/env python
"""Debug startup flow - test each step"""
import sys
import time

print("="*80)
print("DEBUGGING FLASK STARTUP FLOW")
print("="*80)

# Step 1: Import modules
print("\n[1/6] Testing imports...")
start = time.time()
try:
    from app import create_app
    from app.models import Product
    from datetime import datetime, timedelta
    print(f"  ✓ Imports successful ({time.time()-start:.2f}s)")
except Exception as e:
    print(f"  ✗ Import failed: {e}")
    sys.exit(1)

# Step 2: Create app
print("\n[2/6] Creating Flask app...")
start = time.time()
try:
    app = create_app()
    print(f"  ✓ App created ({time.time()-start:.2f}s)")
except Exception as e:
    print(f"  ✗ App creation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 3: Test routes exist
print("\n[3/6] Verifying routes...")
start = time.time()
try:
    routes = [rule.rule for rule in app.url_map.iter_rules() if not rule.rule.startswith('/static')]
    print(f"  ✓ Found {len(routes)} routes ({time.time()-start:.2f}s)")
    for r in sorted(routes)[:5]:
        print(f"    - {r}")
except Exception as e:
    print(f"  ✗ Route check failed: {e}")
    sys.exit(1)

# Step 4: Initialize sample data
print("\n[4/6] Initializing sample data...")
start = time.time()
try:
    sample_products = [
        Product("001", "Milk", 3.99, 50, datetime.now() + timedelta(days=10)),
        Product("002", "Bread", 2.49, 30, datetime.now() + timedelta(days=3)),
    ]
    for product in sample_products:
        product.sales_count = 10
        product.total_revenue = product.sales_count * product.price
        app.inventory_service.add_product(product)
    print(f"  ✓ Sample data added ({time.time()-start:.2f}s)")
except Exception as e:
    print(f"  ✗ Sample data failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 5: Test dashboard analytics
print("\n[5/6] Testing dashboard analytics service...")
start = time.time()
try:
    with app.app_context():
        print("  - Getting dashboard stats...")
        stats = app.analytics_service.get_dashboard_stats()
        print(f"  ✓ Analytics working ({time.time()-start:.2f}s)")
except Exception as e:
    print(f"  ✗ Analytics failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 6: Test route handler
print("\n[6/6] Testing route handler...")
start = time.time()
try:
    with app.test_client() as client:
        print("  - Requesting GET /...")
        response = client.get('/')
        print(f"  ✓ Route returned ({time.time()-start:.2f}s)")
        print(f"    Status: {response.status_code}")
        if response.status_code != 200:
            print(f"    Error: {response.get_data(as_text=True)[:200]}")
except Exception as e:
    print(f"  ✗ Route test failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "="*80)
print("✓ ALL STARTUP STEPS SUCCESSFUL")
print("="*80)
print("\nApp is ready to run. Use: python main.py")

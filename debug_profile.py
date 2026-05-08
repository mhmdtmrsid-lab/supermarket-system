#!/usr/bin/env python
"""Profile the dashboard loading time"""
import time
from app import create_app
from datetime import datetime, timedelta
from app.models import Product

print("="*80)
print("PROFILING DASHBOARD LOAD TIME")
print("="*80)

# Create app and initialize data
print("\n[1] Creating app...")
app = create_app()

print("[2] Adding sample products...")
sample_products = []
for i in range(15):
    product = Product(f"00{i}", f"Product {i}", 10.0 + i, 50 + i*5, 
                      datetime.now() + timedelta(days=10+i))
    product.sales_count = 10 + i
    product.total_revenue = product.sales_count * product.price
    sample_products.append(product)
    app.inventory_service.add_product(product)

print(f"[3] Added {len(sample_products)} products")

# Profile analytics service calls
print("\n" + "="*80)
print("PROFILING ANALYTICS CALLS")
print("="*80)

with app.app_context():
    # Test get_dashboard_stats
    print("\n[Profiling] get_dashboard_stats()...")
    
    # Profile components
    start = time.time()
    stats = app.inventory_service.get_inventory_stats()
    inv_time = time.time() - start
    print(f"  - get_inventory_stats(): {inv_time*1000:.2f}ms")
    
    start = time.time()
    stats = app.checkout_service.get_checkout_stats()
    checkout_time = time.time() - start
    print(f"  - get_checkout_stats(): {checkout_time*1000:.2f}ms")
    
    # Total
    start = time.time()
    stats = app.analytics_service.get_dashboard_stats()
    total_time = time.time() - start
    print(f"  - get_dashboard_stats() TOTAL: {total_time*1000:.2f}ms")
    
    if total_time > 1.0:
        print(f"\n  ⚠ WARNING: Dashboard loading is SLOW ({total_time*1000:.0f}ms)!")
    else:
        print(f"\n  ✓ Dashboard loads quickly ({total_time*1000:.2f}ms)")

# Test full route
print("\n[4] Testing full route with template rendering...")
with app.test_client() as client:
    start = time.time()
    response = client.get('/')
    total_time = time.time() - start
    
    print(f"  - Full GET / request: {total_time*1000:.2f}ms")
    print(f"  - Status: {response.status_code}")
    print(f"  - Response size: {len(response.data)} bytes")
    
    if total_time > 1.0:
        print(f"\n  ⚠ WARNING: Route is SLOW ({total_time*1000:.0f}ms)!")
    else:
        print(f"\n  ✓ Route responds quickly ({total_time*1000:.2f}ms)")

print("\n" + "="*80)
print("CONCLUSION: If all times are < 100ms, then the hang is NOT caused")
print("            by Python code - check browser configuration or network")
print("="*80)

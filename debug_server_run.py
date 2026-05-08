#!/usr/bin/env python
"""Test Flask app running mode"""
import threading
import time
import requests
from app import create_app
from datetime import datetime, timedelta
from app.models import Product

print("="*80)
print("TESTING FLASK SERVER IN RUNNING MODE")
print("="*80)

# Create app and initialize data
print("\n[1/4] Creating app and initializing data...")
app = create_app()

sample_products = [
    Product("001", "Milk", 3.99, 50, datetime.now() + timedelta(days=10)),
    Product("002", "Bread", 2.49, 30, datetime.now() + timedelta(days=3)),
]
for product in sample_products:
    product.sales_count = 10
    product.total_revenue = product.sales_count * product.price
    app.inventory_service.add_product(product)

print("  ✓ App created and data initialized")

# Test 1: Simple request without server
print("\n[2/4] Testing with test client (no server)...")
with app.test_client() as client:
    print("  - Testing GET /...")
    response = client.get('/')
    print(f"  ✓ Status: {response.status_code} (instant)")

# Test 2: Start server in background
print("\n[3/4] Starting real server in background...")
def run_server():
    print("  - Server starting on port 5000...")
    try:
        app.run(debug=False, host='127.0.0.1', port=5000, use_reloader=False)
    except Exception as e:
        print(f"  ✗ Server error: {e}")

server_thread = threading.Thread(target=run_server, daemon=True)
server_thread.start()

# Wait for server to start
print("  - Waiting 3 seconds for server to boot...")
time.sleep(3)

# Test 3: Make HTTP request to running server
print("\n[4/4] Testing HTTP request to running server...")
try:
    print("  - Requesting http://127.0.0.1:5000/...")
    start = time.time()
    response = requests.get('http://127.0.0.1:5000/', timeout=5)
    elapsed = time.time() - start
    print(f"  ✓ Status: {response.status_code}")
    print(f"  ✓ Response time: {elapsed:.3f}s")
    print(f"  ✓ Response size: {len(response.text)} bytes")
    if '<html' in response.text.lower():
        print(f"  ✓ Response contains HTML")
except requests.exceptions.ConnectionError as e:
    print(f"  ✗ Connection failed: {e}")
except requests.exceptions.Timeout:
    print(f"  ✗ Request timed out (5 seconds) - SERVER IS HANGING!")
except Exception as e:
    print(f"  ✗ Request failed: {e}")

print("\n" + "="*80)
print("Test complete")
print("="*80)

#!/usr/bin/env python
"""Test Flask app with debug=True vs debug=False"""
import threading
import time
import requests
from app import create_app
from datetime import datetime, timedelta
from app.models import Product

def test_with_debug(debug_mode):
    print("\n" + "="*80)
    print(f"TESTING WITH DEBUG={debug_mode}")
    print("="*80)
    
    # Create app and initialize data
    app = create_app()
    
    sample_products = [
        Product("001", "Milk", 3.99, 50, datetime.now() + timedelta(days=10)),
        Product("002", "Bread", 2.49, 30, datetime.now() + timedelta(days=3)),
    ]
    for product in sample_products:
        product.sales_count = 10
        product.total_revenue = product.sales_count * product.price
        app.inventory_service.add_product(product)
    
    # Start server in background
    def run_server():
        try:
            print(f"  [Server] Starting with debug={debug_mode}...")
            app.run(debug=debug_mode, host='127.0.0.1', port=5001 if not debug_mode else 5002, use_reloader=False)
        except Exception as e:
            print(f"  [Server] Error: {e}")
    
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    # Wait for server to start
    port = 5002 if debug_mode else 5001
    print(f"  [Main] Waiting 4 seconds for server to boot on port {port}...")
    time.sleep(4)
    
    # Make HTTP request
    try:
        print(f"  [Main] Requesting http://127.0.0.1:{port}/...")
        start = time.time()
        response = requests.get(f'http://127.0.0.1:{port}/', timeout=5)
        elapsed = time.time() - start
        print(f"  ✓ Status: {response.status_code}")
        print(f"  ✓ Response time: {elapsed:.3f}s")
        if elapsed > 1.0:
            print(f"  ⚠ WARNING: Response took {elapsed:.3f}s (slow!)")
        print(f"  ✓ Response size: {len(response.text)} bytes")
    except requests.exceptions.Timeout:
        print(f"  ✗ Request TIMED OUT (5 seconds) - HANGING DETECTED!")
        return False
    except Exception as e:
        print(f"  ✗ Request failed: {e}")
        return False
    
    time.sleep(1)
    return True

print("="*80)
print("DEBUGGING: Testing Flask debug mode effects")
print("="*80)

# Test with debug=False
result1 = test_with_debug(False)

# Test with debug=True  
result2 = test_with_debug(True)

print("\n" + "="*80)
print("SUMMARY")
print("="*80)
print(f"debug=False: {'✓ WORKS' if result1 else '✗ HANGS'}")
print(f"debug=True:  {'✓ WORKS' if result2 else '✗ HANGS'}")
print("\nConclusion: " + ("Debug mode is causing hangs!" if not result2 and result1 else "Issue is elsewhere"))
print("="*80)

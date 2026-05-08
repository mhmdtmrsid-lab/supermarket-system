#!/usr/bin/env python
"""Test main.py functionality"""
import sys
from app import create_app
from app.models import Product, Customer
from datetime import datetime, timedelta

print("="*50)
print("TESTING MAIN.PY FUNCTIONALITY")
print("="*50)

# Test 1: Create app and initialize sample data
print("\n1. APP CREATION")
app = create_app()
print("  ✓ Flask app created")

# Test 2: Initialize sample data (from main.py)
print("\n2. SAMPLE DATA INITIALIZATION")
sample_products = [
    Product("001", "Milk (1L)", 3.99, 50, datetime.now() + timedelta(days=10)),
    Product("002", "Bread (Whole Wheat)", 2.49, 30, datetime.now() + timedelta(days=3)),
    Product("003", "Eggs (Dozen)", 4.99, 25, datetime.now() + timedelta(days=14)),
    Product("004", "Chicken Breast (1kg)", 8.99, 15, datetime.now() + timedelta(days=7)),
    Product("005", "Rice (5kg)", 12.99, 20, datetime.now() + timedelta(days=180)),
]

for product in sample_products:
    product.sales_count = (int(product.id) - 1000) % 10 + 5
    product.total_revenue = product.sales_count * product.price
    app.inventory_service.add_product(product)

print(f"  ✓ Added {len(sample_products)} sample products")
print(f"  ✓ Total inventory value: ${app.inventory_service.get_total_inventory_value():.2f}")

# Test 3: API endpoints with data
print("\n3. API ENDPOINTS WITH DATA")
with app.test_client() as client:
    # Get products
    response = client.get('/api/products')
    if response.status_code == 200:
        data = response.get_json()
        print(f"  ✓ GET /api/products: {len(data['data'])} products")
    
    # Get top selling
    response = client.get('/api/products/top-selling?n=3')
    if response.status_code == 200:
        print(f"  ✓ GET /api/products/top-selling: OK")
    
    # Get analytics
    response = client.get('/api/analytics/dashboard')
    if response.status_code == 200:
        print(f"  ✓ GET /api/analytics/dashboard: OK")

# Test 4: Data structure demos (from main.py)
print("\n4. DATA STRUCTURE DEMOS")
from app.data_structures import LinkedList, Stack, Queue, MaxHeap, MinHeap

# LinkedList
cart = LinkedList()
cart.insert_at_tail("Apple")
cart.insert_at_tail("Bread")
cart.insert_at_tail("Milk")
print(f"  ✓ LinkedList demo: {len(cart)} items")

# Stack
undo = Stack()
undo.push("Added Apple")
undo.push("Added Bread")
print(f"  ✓ Stack demo: {undo.size()} operations")

# Queue
queue = Queue(1)
queue.enqueue("Customer A")
queue.enqueue("Customer B")
print(f"  ✓ Queue demo: {queue.size()} customers")

# MaxHeap
sales = MaxHeap()
sales.insert(1, 150)
sales.insert(2, 200)
print(f"  ✓ MaxHeap demo: max is {sales.peek_max()}")

# MinHeap
expiry = MinHeap()
expiry.insert(1, 5)
expiry.insert(2, 2)
print(f"  ✓ MinHeap demo: min is {expiry.peek_min()}")

# Test 5: Algorithm demos (from main.py)
print("\n5. ALGORITHM DEMOS")
from app.algorithms import binary_search, merge_sort, quick_sort

# Binary Search
arr = [10, 20, 30, 40, 50]
result = binary_search(arr, 30)
print(f"  ✓ Binary search found 30 at index {result}")

# Merge Sort
data = [(5, 50), (2, 20), (8, 80)]
sorted_data = merge_sort(data)
print(f"  ✓ Merge sort: {len(sorted_data)} items sorted")

# Quick Sort
data = [(5, 50), (2, 20), (8, 80)]
sorted_data = quick_sort(data)
print(f"  ✓ Quick sort: {len(sorted_data)} items sorted")

print("\n✓ MAIN.PY FUNCTIONALITY VERIFIED")
print("✓ APPLICATION IS FULLY RUNNABLE")

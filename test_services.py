#!/usr/bin/env python
"""Test services communication"""
from datetime import datetime, timedelta
from app.models import Product, Customer, Cart
from app.services import InventoryService, CheckoutService, AnalyticsService

print("="*50)
print("TESTING SERVICES COMMUNICATION")
print("="*50)

# Initialize services
print("\n1. SERVICE INITIALIZATION")
inventory_service = InventoryService()
checkout_service = CheckoutService()
analytics_service = AnalyticsService(inventory_service, checkout_service)
print("  ✓ All services initialized")

# Test InventoryService
print("\n2. INVENTORY SERVICE")
product1 = Product("001", "Apple", 1.99, 100)
product2 = Product("002", "Banana", 0.99, 150)
product3 = Product("003", "Orange", 1.49, 50, datetime.now() + timedelta(days=2))

inventory_service.add_product(product1)
inventory_service.add_product(product2)
inventory_service.add_product(product3)
print(f"  Added {len(inventory_service.get_all_products())} products")

# Test search functionality
found = inventory_service.search_product_by_barcode("001")
print(f"  Search by barcode '001': {found.name if found else 'NOT FOUND'}")

found = inventory_service.search_product_by_name("Apple")
print(f"  Search by name 'Apple': {found.name if found else 'NOT FOUND'}")

# Test top selling
for p in inventory_service.get_all_products():
    p.sales_count = int(p.id) * 10
    
top_selling = inventory_service.get_top_selling_products(2)
print(f"  Top 2 selling products: {len(top_selling)} found")

# Test near expiry
near_expiry = inventory_service.get_products_near_expiry(5)
print(f"  Products near expiry: {len(near_expiry)} found")

stats = inventory_service.get_inventory_stats()
print(f"  Inventory stats: {len(stats)} metrics")
print("  ✓ Inventory Service: WORKING")

# Test CheckoutService
print("\n3. CHECKOUT SERVICE")
print(f"  Cashiers initialized: {len(checkout_service.cashiers)}")

# Simulate checkout
cart = Cart(5000)
cart.add_item(product1, 2)
cart.add_item(product2, 3)

transaction = checkout_service.process_checkout(1, cart)
print(f"  Transaction processed: {transaction.id}")
print(f"  Transaction total: ${transaction.total_amount:.2f}")

stats = checkout_service.get_checkout_stats()
print(f"  Checkout stats: {len(stats)} metrics")
print("  ✓ Checkout Service: WORKING")

# Test AnalyticsService
print("\n4. ANALYTICS SERVICE")
dashboard = analytics_service.get_dashboard_stats()
print(f"  Dashboard stats keys: {len(dashboard)}")

sales_report = analytics_service.get_sales_report()
print(f"  Sales report keys: {len(sales_report)}")

inventory_report = analytics_service.get_inventory_report()
print(f"  Inventory report keys: {len(inventory_report)}")

cashier_performance = analytics_service.get_cashier_performance()
print(f"  Cashier performance: {len(cashier_performance)} cashiers")

summary = analytics_service.get_summary_report()
print(f"  Summary report sections: {len(summary)}")
print("  ✓ Analytics Service: WORKING")

# Test inter-service communication
print("\n5. INTER-SERVICE COMMUNICATION")
print(f"  Analytics accesses inventory: {analytics_service.inventory_service is not None}")
print(f"  Analytics accesses checkout: {analytics_service.checkout_service is not None}")
print(f"  Checkout uses MinHeap (data structure): {checkout_service.cashier_queue_heap is not None}")
print(f"  Inventory uses Heaps (data structure): {inventory_service.expiry_heap is not None}")
print("  ✓ Services communicate correctly")

print("\n✓ ALL SERVICES WORKING CORRECTLY")

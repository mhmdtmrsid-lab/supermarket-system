#!/usr/bin/env python
"""
Quick-start entry point - directly runs the server without menu
"""
import sys
from datetime import datetime, timedelta
from app import create_app
from app.models import Product

def main():
    """Run the server directly"""
    print("="*80)
    print("🛒 SUPERMARKET MANAGEMENT SYSTEM - QUICK START")
    print("="*80)
    
    # Create app
    print("\n[1/3] Creating Flask app...")
    app = create_app()
    print("  ✓ App created")
    
    # Initialize sample data
    print("\n[2/3] Initializing sample data...")
    sample_products = [
        Product("001", "Milk (1L)", 3.99, 50, datetime.now() + timedelta(days=10)),
        Product("002", "Bread (Whole Wheat)", 2.49, 30, datetime.now() + timedelta(days=3)),
        Product("003", "Eggs (Dozen)", 4.99, 25, datetime.now() + timedelta(days=14)),
        Product("004", "Chicken Breast (1kg)", 8.99, 15, datetime.now() + timedelta(days=7)),
        Product("005", "Rice (5kg)", 12.99, 20, datetime.now() + timedelta(days=180)),
        Product("006", "Pasta (500g)", 1.99, 40, datetime.now() + timedelta(days=365)),
        Product("007", "Tomato Sauce (500ml)", 2.29, 35, datetime.now() + timedelta(days=365)),
        Product("008", "Olive Oil (750ml)", 6.99, 12, datetime.now() + timedelta(days=200)),
        Product("009", "Apple (1kg)", 3.49, 50, datetime.now() + timedelta(days=5)),
        Product("010", "Banana (1kg)", 1.99, 60, datetime.now() + timedelta(days=2)),
        Product("011", "Orange Juice (1L)", 2.79, 25, datetime.now() + timedelta(days=14)),
        Product("012", "Yogurt (500g)", 3.49, 20, datetime.now() + timedelta(days=8)),
        Product("013", "Cheese (500g)", 5.99, 18, datetime.now() + timedelta(days=30)),
        Product("014", "Butter (250g)", 4.49, 15, datetime.now() + timedelta(days=60)),
        Product("015", "Coffee (500g)", 7.99, 10, datetime.now() + timedelta(days=180)),
    ]
    
    for product in sample_products:
        product.sales_count = (int(product.id) - 1000) % 10 + 5
        product.total_revenue = product.sales_count * product.price
        app.inventory_service.add_product(product)
    
    print(f"  ✓ Added {len(sample_products)} products")
    
    # Start server
    print("\n[3/3] Starting server...")
    print("="*80)
    print("\n✅ SERVER READY!")
    print("\n🌐 Open your browser and go to: http://localhost:5000")
    print("\n⌨️  Press Ctrl+C to stop the server\n")
    print("="*80 + "\n")
    
    try:
        app.run(
            debug=False,
            host='127.0.0.1',
            port=5000,
            threaded=True,
            use_reloader=False
        )
    except KeyboardInterrupt:
        print("\n\n✅ Server stopped gracefully.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Server error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()

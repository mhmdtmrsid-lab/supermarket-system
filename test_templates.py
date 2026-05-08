#!/usr/bin/env python
"""Test template rendering and links"""
from app import create_app

print("="*50)
print("TESTING TEMPLATES AND LINKS")
print("="*50)

app = create_app()

with app.test_client() as client:
    # Test all templates render
    templates = [
        ('/', 'Dashboard'),
        ('/products', 'Products'),
        ('/checkout', 'Checkout'),
        ('/analytics', 'Analytics'),
    ]
    
    print("\n1. TEMPLATE RENDERING")
    for route, name in templates:
        response = client.get(route)
        if response.status_code == 200:
            html = response.get_data(as_text=True)
            
            # Check for navbar
            if 'navbar' in html.lower():
                print(f"  ✓ {name}: Navbar found")
            else:
                print(f"  ✗ {name}: Navbar missing")
            
            # Check for title
            if name.lower() in html.lower():
                print(f"  ✓ {name}: Title found")
            else:
                print(f"  ? {name}: Title text not found")
        else:
            print(f"  ✗ {name}: Failed ({response.status_code})")
    
    print("\n2. STATIC FILES LINKING")
    # Check CSS link
    response = client.get('/')
    html = response.get_data(as_text=True)
    if 'static/css/style.css' in html or '/static/css/style.css' in html:
        print("  ✓ CSS file linked correctly")
    else:
        print("  ✗ CSS file link missing")
    
    if 'static/js/script.js' in html or '/static/js/script.js' in html:
        print("  ✓ JS file linked correctly")
    else:
        print("  ✗ JS file link missing")
    
    # Check static files exist
    response = client.get('/static/css/style.css')
    if response.status_code == 200:
        print("  ✓ CSS file accessible")
    else:
        print(f"  ✗ CSS file not accessible ({response.status_code})")
    
    response = client.get('/static/js/script.js')
    if response.status_code == 200:
        print("  ✓ JS file accessible")
    else:
        print(f"  ✗ JS file not accessible ({response.status_code})")
    
    print("\n3. NAVIGATION LINKS")
    response = client.get('/')
    html = response.get_data(as_text=True)
    
    nav_links = [
        ('dashboard', '/'),
        ('products', '/products'),
        ('checkout', '/checkout'),
        ('analytics', '/analytics'),
    ]
    
    for link_name, link_path in nav_links:
        if link_path in html or f'href="{link_path}"' in html.lower():
            print(f"  ✓ Navigation link to {link_name} found")
        else:
            print(f"  ✗ Navigation link to {link_name} missing")

print("\n✓ TEMPLATE TESTING COMPLETE")

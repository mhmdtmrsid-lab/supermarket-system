"""Flask Routes"""
from flask import Blueprint, render_template, request, jsonify, current_app
from app.models import Product, Customer, Cart
from datetime import datetime, timedelta

# Create blueprints
api_bp = Blueprint('api', __name__, url_prefix='/api')
web_bp = Blueprint('web', __name__)


# ==================== Web Routes ====================

@web_bp.route('/')
def dashboard():
    """Dashboard page"""
    stats = current_app.analytics_service.get_dashboard_stats()
    return render_template('dashboard.html', stats=stats)


@web_bp.route('/products')
def products():
    """Products management page"""
    products = current_app.inventory_service.get_all_products()
    return render_template('products.html', products=products)


@web_bp.route('/checkout')
def checkout():
    """Checkout page"""
    cashiers = current_app.checkout_service.cashiers
    return render_template('checkout.html', cashiers=cashiers)


@web_bp.route('/analytics')
def analytics():
    """Analytics page"""
    report = current_app.analytics_service.get_summary_report()
    return render_template('analytics.html', report=report)


# ==================== API Routes - Products ====================

@api_bp.route('/products', methods=['GET'])
def get_products():
    """Get all products"""
    products = current_app.inventory_service.get_all_products()
    return jsonify({
        'status': 'success',
        'data': [p.to_dict() for p in products]
    })


@api_bp.route('/products', methods=['POST'])
def add_product():
    """Add a new product"""
    data = request.json
    try:
        product = Product(
            barcode=data['barcode'],
            name=data['name'],
            price=float(data['price']),
            quantity=int(data['quantity']),
            expiry_date=datetime.strptime(data.get('expiry_date', ''), '%Y-%m-%d') if data.get('expiry_date') else None
        )
        current_app.inventory_service.add_product(product)
        return jsonify({
            'status': 'success',
            'data': product.to_dict()
        }), 201
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400


@api_bp.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get product by ID"""
    product = current_app.inventory_service.get_product_by_id(product_id)
    if not product:
        return jsonify({'status': 'error', 'message': 'Product not found'}), 404
    return jsonify({'status': 'success', 'data': product.to_dict()})


@api_bp.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    """Update product"""
    data = request.json
    current_app.inventory_service.update_product(product_id, **data)
    product = current_app.inventory_service.get_product_by_id(product_id)
    return jsonify({
        'status': 'success',
        'data': product.to_dict() if product else None
    })


@api_bp.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    """Delete product"""
    success = current_app.inventory_service.remove_product(product_id)
    if success:
        return jsonify({'status': 'success', 'message': 'Product deleted'})
    return jsonify({'status': 'error', 'message': 'Product not found'}), 404


@api_bp.route('/products/search/barcode/<barcode>', methods=['GET'])
def search_by_barcode(barcode):
    """Search product by barcode"""
    product = current_app.inventory_service.search_product_by_barcode(barcode)
    if not product:
        return jsonify({'status': 'error', 'message': 'Product not found'}), 404
    return jsonify({'status': 'success', 'data': product.to_dict()})


@api_bp.route('/products/search/name/<name>', methods=['GET'])
def search_by_name(name):
    """Search product by name"""
    product = current_app.inventory_service.search_product_by_name(name)
    if not product:
        return jsonify({'status': 'error', 'message': 'Product not found'}), 404
    return jsonify({'status': 'success', 'data': product.to_dict()})


@api_bp.route('/products/top-selling', methods=['GET'])
def get_top_selling():
    """Get top selling products"""
    n = request.args.get('n', 5, type=int)
    products = current_app.inventory_service.get_top_selling_products(n)
    return jsonify({
        'status': 'success',
        'data': [p.to_dict() for p in products]
    })


@api_bp.route('/products/near-expiry', methods=['GET'])
def get_near_expiry():
    """Get products near expiry"""
    n = request.args.get('n', 5, type=int)
    products = current_app.inventory_service.get_products_near_expiry(n)
    return jsonify({
        'status': 'success',
        'data': [p.to_dict() for p in products]
    })


@api_bp.route('/products/low-stock', methods=['GET'])
def get_low_stock():
    """Get low stock products"""
    threshold = request.args.get('threshold', 10, type=int)
    products = current_app.inventory_service.get_low_stock_products(threshold)
    return jsonify({
        'status': 'success',
        'data': [p.to_dict() for p in products]
    })


# ==================== API Routes - Checkout ====================

@api_bp.route('/cashiers', methods=['GET'])
def get_cashiers():
    """Get all cashiers"""
    cashiers = current_app.checkout_service.cashiers
    return jsonify({
        'status': 'success',
        'data': [c.to_dict() for c in cashiers]
    })


@api_bp.route('/cashiers/shortest-queue', methods=['GET'])
def get_shortest_queue():
    """Get cashier with shortest queue"""
    cashier = current_app.checkout_service.get_shortest_queue()
    if not cashier:
        return jsonify({'status': 'error', 'message': 'No cashiers available'}), 404
    return jsonify({'status': 'success', 'data': cashier.to_dict()})


@api_bp.route('/checkout', methods=['POST'])
def process_checkout():
    """Process checkout"""
    data = request.json
    try:
        cashier_id = int(data['cashier_id'])
        product_id = int(data['product_id'])
        quantity = int(data['quantity'])
        customer_id = int(data.get('customer_id', 0))
        
        product = current_app.inventory_service.get_product_by_id(product_id)
        if not product:
            return jsonify({'status': 'error', 'message': 'Product not found'}), 404
        
        if product.quantity < quantity:
            return jsonify({'status': 'error', 'message': 'Insufficient stock'}), 400
        
        cart = Cart(customer_id)
        cart.add_item(product, quantity)
        
        transaction = current_app.checkout_service.process_checkout(cashier_id, cart)
        
        # Update product stock
        product.update_stock(-quantity)
        
        return jsonify({
            'status': 'success',
            'data': transaction.to_dict()
        }), 201
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400


@api_bp.route('/checkout/undo/<int:cashier_id>', methods=['POST'])
def undo_checkout(cashier_id):
    """Undo last transaction"""
    transaction = current_app.checkout_service.undo_last_transaction(cashier_id)
    if not transaction:
        return jsonify({'status': 'error', 'message': 'No transaction to undo'}), 404
    return jsonify({
        'status': 'success',
        'data': transaction.to_dict()
    })


@api_bp.route('/transactions', methods=['GET'])
def get_transactions():
    """Get all transactions"""
    transactions = current_app.checkout_service.get_all_transactions()
    return jsonify({
        'status': 'success',
        'data': [t.to_dict() for t in transactions]
    })


@api_bp.route('/transactions/<int:transaction_id>', methods=['GET'])
def get_transaction(transaction_id):
    """Get transaction by ID"""
    transaction = current_app.checkout_service.get_transaction_by_id(transaction_id)
    if not transaction:
        return jsonify({'status': 'error', 'message': 'Transaction not found'}), 404
    return jsonify({'status': 'success', 'data': transaction.to_dict()})


# ==================== API Routes - Analytics ====================

@api_bp.route('/analytics/dashboard', methods=['GET'])
def analytics_dashboard():
    """Get dashboard statistics"""
    stats = current_app.analytics_service.get_dashboard_stats()
    return jsonify({'status': 'success', 'data': stats})


@api_bp.route('/analytics/sales', methods=['GET'])
def analytics_sales():
    """Get sales report"""
    report = current_app.analytics_service.get_sales_report()
    return jsonify({'status': 'success', 'data': report})


@api_bp.route('/analytics/inventory', methods=['GET'])
def analytics_inventory():
    """Get inventory report"""
    report = current_app.analytics_service.get_inventory_report()
    return jsonify({'status': 'success', 'data': report})


@api_bp.route('/analytics/cashiers', methods=['GET'])
def analytics_cashiers():
    """Get cashier performance"""
    performance = current_app.analytics_service.get_cashier_performance()
    return jsonify({'status': 'success', 'data': performance})


@api_bp.route('/analytics/summary', methods=['GET'])
def analytics_summary():
    """Get summary report"""
    report = current_app.analytics_service.get_summary_report()
    return jsonify({'status': 'success', 'data': report})

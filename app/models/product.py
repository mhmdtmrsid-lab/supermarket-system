"""Product Model"""
from datetime import datetime, timedelta


class Product:
    """Product class to represent supermarket items"""
    
    _id_counter = 1000
    
    def __init__(self, barcode, name, price, quantity, expiry_date=None):
        self.id = Product._id_counter
        Product._id_counter += 1
        
        self.barcode = barcode
        self.name = name
        self.price = price
        self.quantity = quantity
        self.expiry_date = expiry_date or (datetime.now() + timedelta(days=30))
        self.sales_count = 0
        self.total_revenue = 0.0
        self.created_at = datetime.now()
    
    def update_stock(self, quantity_change):
        """Update product quantity"""
        self.quantity += quantity_change
        if quantity_change > 0:
            self.sales_count += quantity_change
            self.total_revenue += self.price * quantity_change
    
    def get_expiry_days(self):
        """Calculate days until expiry"""
        days_left = (self.expiry_date - datetime.now()).days
        return max(0, days_left)
    
    def is_expired(self):
        """Check if product is expired"""
        return self.get_expiry_days() <= 0
    
    def is_near_expiry(self, threshold_days=7):
        """Check if product is near expiry"""
        return 0 < self.get_expiry_days() <= threshold_days
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'barcode': self.barcode,
            'name': self.name,
            'price': round(self.price, 2),
            'quantity': self.quantity,
            'expiry_date': self.expiry_date.strftime('%Y-%m-%d'),
            'expiry_days': self.get_expiry_days(),
            'sales_count': self.sales_count,
            'total_revenue': round(self.total_revenue, 2),
            'is_expired': self.is_expired(),
            'is_near_expiry': self.is_near_expiry()
        }
    
    def __str__(self):
        return f"{self.name} (${self.price}) - Qty: {self.quantity}"
    
    def __repr__(self):
        return f"Product({self.barcode}, {self.name}, ${self.price})"

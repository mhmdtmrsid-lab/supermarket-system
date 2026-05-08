"""Customer Model"""
from datetime import datetime


class Customer:
    """Customer class"""
    
    _id_counter = 5000
    
    def __init__(self, name, email=None, phone=None):
        self.id = Customer._id_counter
        Customer._id_counter += 1
        
        self.name = name
        self.email = email
        self.phone = phone
        self.total_purchases = 0
        self.total_spent = 0.0
        self.transaction_count = 0
        self.created_at = datetime.now()
    
    def add_transaction(self, amount):
        """Record a purchase"""
        self.total_spent += amount
        self.transaction_count += 1
        self.total_purchases = self.transaction_count
    
    def get_average_purchase(self):
        """Get average purchase amount"""
        if self.transaction_count == 0:
            return 0
        return self.total_spent / self.transaction_count
    
    def is_vip(self):
        """Check if customer is VIP (spent more than $500)"""
        return self.total_spent >= 500
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'total_purchases': self.total_purchases,
            'total_spent': round(self.total_spent, 2),
            'average_purchase': round(self.get_average_purchase(), 2),
            'is_vip': self.is_vip()
        }
    
    def __str__(self):
        return f"{self.name} (${self.total_spent:.2f})"
    
    def __repr__(self):
        return f"Customer({self.id}, {self.name})"

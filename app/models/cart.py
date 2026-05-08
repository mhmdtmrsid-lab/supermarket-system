"""Cart Model using Linked List"""
from datetime import datetime
from app.data_structures import LinkedList


class CartItem:
    """Represents an item in the cart"""
    
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
        self.added_at = datetime.now()
    
    def get_total_price(self):
        """Calculate total price for this item"""
        return self.product.price * self.quantity
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'product_id': self.product.id,
            'product_name': self.product.name,
            'price': round(self.product.price, 2),
            'quantity': self.quantity,
            'total': round(self.get_total_price(), 2)
        }
    
    def __str__(self):
        return f"{self.product.name} x{self.quantity}"


class Cart:
    """
    Shopping cart using Linked List
    Allows O(1) additions and removals
    """
    
    def __init__(self, customer_id):
        self.customer_id = customer_id
        self.items = LinkedList()  # Using Linked List for O(1) insertions
        self.created_at = datetime.now()
    
    def add_item(self, product, quantity):
        """
        Add item to cart
        Time Complexity: O(1)
        """
        cart_item = CartItem(product, quantity)
        self.items.insert_at_tail(cart_item)
    
    def remove_item(self, product_id):
        """
        Remove item by product ID
        Time Complexity: O(n)
        """
        items = self.items.get_all()
        for i, item in enumerate(items):
            if item.product.id == product_id:
                self.items.delete_at_position(i)
                return True
        return False
    
    def update_quantity(self, product_id, new_quantity):
        """
        Update quantity of an item
        Time Complexity: O(n)
        """
        if new_quantity <= 0:
            return self.remove_item(product_id)
        
        items = self.items.get_all()
        for item in items:
            if item.product.id == product_id:
                item.quantity = new_quantity
                return True
        return False
    
    def get_total_price(self):
        """
        Calculate total cart price
        Time Complexity: O(n)
        """
        total = 0
        for item in self.items.get_all():
            total += item.get_total_price()
        return total
    
    def get_item_count(self):
        """
        Get total number of items
        Time Complexity: O(1)
        """
        return len(self.items)
    
    def get_items(self):
        """
        Get all items in cart
        Time Complexity: O(n)
        """
        return self.items.get_all()
    
    def clear(self):
        """Clear the cart"""
        self.items.clear()
    
    def is_empty(self):
        """Check if cart is empty"""
        return len(self.items) == 0
    
    def to_dict(self):
        """Convert cart to dictionary"""
        items = self.items.get_all()
        return {
            'customer_id': self.customer_id,
            'item_count': len(items),
            'items': [item.to_dict() for item in items],
            'total_price': round(self.get_total_price(), 2),
            'created_at': self.created_at.isoformat()
        }
    
    def __str__(self):
        return f"Cart ({self.get_item_count()} items, ${self.get_total_price():.2f})"

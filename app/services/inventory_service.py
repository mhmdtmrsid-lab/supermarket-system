"""Inventory Service"""
from app.algorithms import binary_search_by_key, linear_search_by_key
from app.data_structures import MinHeap, MaxHeap


class InventoryService:
    """Service for managing inventory and products"""
    
    def __init__(self):
        self.products = []
        self.expiry_heap = MinHeap()
        self.sales_heap = MaxHeap()
    
    def add_product(self, product):
        """Add a new product to inventory"""
        self.products.append(product)
        self.products.sort(key=lambda p: p.barcode)
        self.expiry_heap.insert(product.id, product.get_expiry_days())
        self.sales_heap.insert(product.id, product.sales_count)
        return product
    
    def remove_product(self, product_id):
        """Remove product from inventory"""
        for i, p in enumerate(self.products):
            if p.id == product_id:
                self.products.pop(i)
                return True
        return False
    
    def get_product_by_id(self, product_id):
        """Get product by ID"""
        for product in self.products:
            if product.id == product_id:
                return product
        return None
    
    def search_product_by_barcode(self, barcode):
        """
        Search product by barcode using Binary Search
        Time Complexity: O(log n)
        """
        sorted_by_barcode = sorted(self.products, key=lambda p: p.barcode)
        index = binary_search_by_key(sorted_by_barcode, barcode, lambda p: p.barcode)
        return sorted_by_barcode[index] if index != -1 else None
    
    def search_product_by_name(self, name):
        """
        Search product by name using Linear Search
        Time Complexity: O(n)
        """
        if not name:
            return None
        index = linear_search_by_key(self.products, name.lower(), lambda p: p.name.lower())
        return self.products[index] if index != -1 else None
        
    def search_product_by_name_exact(self, name):
        """
        Check for exact name match (case-insensitive) to prevent duplicates
        """
        if not name:
            return None
        name_lower = name.strip().lower()
        for p in self.products:
            if p.name.strip().lower() == name_lower:
                return p
        return None

    def generate_barcode(self):
        """Generate a sequential 3-digit barcode like 001, 002..."""
        max_barcode = 0
        for p in self.products:
            try:
                bc = int(p.barcode)
                if bc > max_barcode:
                    max_barcode = bc
            except ValueError:
                pass
        return f"{max_barcode + 1:03d}"
    
    def get_all_products(self):
        """Get all products"""
        return self.products
    
    def get_products_near_expiry(self, n=5, threshold_days=7):
        """
        Get products near expiry using Min Heap
        Time Complexity: O(n log n)
        """
        self.expiry_heap.heap = []
        for product in self.products:
            if product.is_near_expiry(threshold_days):
                self.expiry_heap.insert(product.id, product.get_expiry_days())
        
        expiry_list = self.expiry_heap.get_top_n(n)
        result = []
        for product_id, _ in expiry_list:
            product = self.get_product_by_id(product_id)
            if product:
                result.append(product)
        return result
    
    def get_top_selling_products(self, n=5):
        """
        Get top selling products using Max Heap
        Time Complexity: O(n log n)
        """
        self.sales_heap.heap = []
        for product in self.products:
            self.sales_heap.insert(product.id, product.sales_count)
        
        sales_list = self.sales_heap.get_top_n(n)
        result = []
        for product_id, _ in sales_list:
            product = self.get_product_by_id(product_id)
            if product:
                result.append(product)
        return result
    
    def update_product(self, product_id, **kwargs):
        """Update product details"""
        product = self.get_product_by_id(product_id)
        if not product:
            return False
        
        for key, value in kwargs.items():
            if hasattr(product, key):
                setattr(product, key, value)
        return True
    
    def get_low_stock_products(self, threshold=10):
        """Get products with low stock"""
        return [p for p in self.products if p.quantity < threshold]
    
    def get_expired_products(self):
        """Get expired products"""
        return [p for p in self.products if p.is_expired()]
    
    def get_total_inventory_value(self):
        """Calculate total inventory value"""
        return sum(p.price * p.quantity for p in self.products)
    
    def get_inventory_stats(self):
        """Get inventory statistics"""
        total_products = len(self.products)
        total_items = sum(p.quantity for p in self.products)
        total_value = self.get_total_inventory_value()
        low_stock = len(self.get_low_stock_products())
        expired = len(self.get_expired_products())
        near_expiry = len(self.get_products_near_expiry(n=100))
        
        return {
            'total_products': total_products,
            'total_items': total_items,
            'total_value': round(total_value, 2),
            'low_stock_count': low_stock,
            'expired_count': expired,
            'near_expiry_count': near_expiry
        }

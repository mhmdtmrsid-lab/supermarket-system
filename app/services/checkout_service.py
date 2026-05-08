"""Checkout Service"""
from datetime import datetime
from app.models import Cashier, Transaction
from app.data_structures import MinHeap


class CheckoutService:
    """Service for managing checkout and transactions"""
    
    def __init__(self):
        self.cashiers = []
        self.transactions = []
        self.cashier_queue_heap = MinHeap()
        self.initialize_cashiers(3)  # Initialize with 3 cashiers
    
    def initialize_cashiers(self, count=3):
        """Initialize cashiers"""
        for i in range(count):
            cashier = Cashier(f"Cashier-{i+1}")
            self.cashiers.append(cashier)
    
    def add_cashier(self, name=None):
        """Add a new cashier"""
        if name is None:
            name = f"Cashier-{len(self.cashiers) + 1}"
        cashier = Cashier(name)
        self.cashiers.append(cashier)
        return cashier
    
    def get_cashier_by_id(self, cashier_id):
        """Get cashier by ID"""
        for cashier in self.cashiers:
            if cashier.id == cashier_id:
                return cashier
        return None
    
    def get_shortest_queue(self):
        """
        Get cashier with shortest queue using Min Heap
        Time Complexity: O(log n)
        """
        if not self.cashiers:
            return None
        
        # Rebuild heap with current queue lengths
        self.cashier_queue_heap.heap = []
        for cashier in self.cashiers:
            self.cashier_queue_heap.insert(cashier.id, cashier.queue.size())
        
        cashier_id, _ = self.cashier_queue_heap.peek_min()
        return self.get_cashier_by_id(cashier_id)
    
    def assign_customer_to_queue(self, customer):
        """
        Assign customer to shortest queue
        Time Complexity: O(log n)
        """
        cashier = self.get_shortest_queue()
        if cashier:
            cashier.add_customer_to_queue(customer)
            return cashier
        return None
    
    def process_checkout(self, cashier_id, cart):
        """
        Process checkout for a customer
        Time Complexity: O(1) for transaction processing
        """
        cashier = self.get_cashier_by_id(cashier_id)
        if not cashier:
            return None
        
        items = cart.get_items()
        total = cart.get_total_price()
        
        transaction = Transaction(cart.customer_id, items, total)
        transaction = cashier.process_transaction(transaction)
        
        self.transactions.append(transaction)
        cart.clear()
        
        return transaction
    
    def undo_last_transaction(self, cashier_id):
        """
        Undo the last transaction for a cashier
        Time Complexity: O(1)
        """
        cashier = self.get_cashier_by_id(cashier_id)
        if not cashier:
            return None
        
        transaction = cashier.undo_last_transaction()
        if transaction in self.transactions:
            self.transactions.remove(transaction)
        
        return transaction
    
    def get_all_transactions(self):
        """Get all transactions"""
        return self.transactions
    
    def get_cashier_stats(self):
        """Get statistics for all cashiers"""
        stats = []
        for cashier in self.cashiers:
            stats.append(cashier.to_dict())
        return stats
    
    def get_checkout_stats(self):
        """Get checkout statistics"""
        total_transactions = len(self.transactions)
        total_revenue = sum(t.total_amount for t in self.transactions if t.status == 'completed')
        completed_transactions = len([t for t in self.transactions if t.status == 'completed'])
        
        return {
            'total_transactions': total_transactions,
            'completed_transactions': completed_transactions,
            'total_revenue': round(total_revenue, 2),
            'average_transaction': round(total_revenue / completed_transactions if completed_transactions > 0 else 0, 2),
            'cashier_count': len(self.cashiers),
            'total_queue_length': sum(c.queue.size() for c in self.cashiers)
        }
    
    def get_transaction_by_id(self, transaction_id):
        """Get transaction by ID"""
        for transaction in self.transactions:
            if transaction.id == transaction_id:
                return transaction
        return None
    
    def get_cashier_transactions(self, cashier_id):
        """Get all transactions for a specific cashier"""
        return [t for t in self.transactions if t.cashier_id == cashier_id]

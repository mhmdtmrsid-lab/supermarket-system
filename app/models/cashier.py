"""Cashier and Transaction Model"""
from datetime import datetime
from app.data_structures import Queue, Stack


class Transaction:
    """Represents a transaction at checkout"""
    
    _transaction_id = 10000
    
    def __init__(self, customer_id, items, total_amount):
        self.id = Transaction._transaction_id
        Transaction._transaction_id += 1
        
        self.customer_id = customer_id
        self.items = items  # List of cart items
        self.total_amount = total_amount
        self.payment_method = None
        self.timestamp = datetime.now()
        self.status = 'pending'  # pending, completed, cancelled
        self.cashier_id = None
    
    def complete(self, payment_method, cashier_id):
        """Mark transaction as completed"""
        self.payment_method = payment_method
        self.cashier_id = cashier_id
        self.status = 'completed'
    
    def cancel(self):
        """Cancel the transaction"""
        self.status = 'cancelled'
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'customer_id': self.customer_id,
            'item_count': len(self.items),
            'total_amount': round(self.total_amount, 2),
            'payment_method': self.payment_method,
            'status': self.status,
            'timestamp': self.timestamp.isoformat(),
            'cashier_id': self.cashier_id
        }
    
    def __str__(self):
        return f"Transaction #{self.id} - ${self.total_amount:.2f}"


class Cashier:
    """Cashier class representing a checkout counter"""
    
    _cashier_id = 1
    
    def __init__(self, name):
        self.id = Cashier._cashier_id
        Cashier._cashier_id += 1
        
        self.name = name
        self.queue = Queue(self.id)
        self.undo_stack = Stack()  # For undo operations
        self.completed_transactions = []
        self.total_transactions = 0
        self.total_revenue = 0.0
    
    def add_customer_to_queue(self, customer):
        """Add customer to cashier's queue"""
        self.queue.enqueue(customer)
    
    def process_customer(self):
        """Process next customer in queue"""
        if self.queue.is_empty():
            return None
        return self.queue.dequeue()
    
    def process_transaction(self, transaction):
        """Process and save transaction"""
        transaction.complete('cash', self.id)
        self.completed_transactions.append(transaction)
        self.undo_stack.push(transaction)
        self.total_transactions += 1
        self.total_revenue += transaction.total_amount
        return transaction
    
    def undo_last_transaction(self):
        """
        Undo the last transaction
        Time Complexity: O(1)
        """
        if self.undo_stack.is_empty():
            return None
        
        transaction = self.undo_stack.pop()
        transaction.cancel()
        if transaction in self.completed_transactions:
            self.completed_transactions.remove(transaction)
        self.total_transactions = max(0, self.total_transactions - 1)
        self.total_revenue -= transaction.total_amount
        return transaction
    
    def get_queue_length(self):
        """Get current queue length"""
        return self.queue.size()
    
    def get_average_transaction(self):
        """Get average transaction amount"""
        if self.total_transactions == 0:
            return 0
        return self.total_revenue / self.total_transactions
    
    def to_dict(self):
        """Convert to dictionary"""
        q_items = []
        for c in self.queue.items:
            q_items.append(c.to_dict())
            
        return {
            'id': self.id,
            'name': self.name,
            'queue_length': self.get_queue_length(),
            'total_transactions': self.total_transactions,
            'total_revenue': round(self.total_revenue, 2),
            'average_transaction': round(self.get_average_transaction(), 2),
            'queue_items': q_items
        }
    
    def __str__(self):
        return f"Cashier {self.id} ({self.name}) - Queue: {self.queue.size()}"
    
    def __lt__(self, other):
        """Compare cashiers by queue length (for heap)"""
        return self.queue.size() < other.queue.size()

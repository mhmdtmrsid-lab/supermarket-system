"""
Queue Data Structure - Used for cashier queue management
Time Complexity: O(1) for all operations (enqueue, dequeue, peek)
"""


class Queue:
    """Queue implementation (FIFO - First In First Out)"""
    
    def __init__(self, queue_id):
        self.items = []
        self.queue_id = queue_id
        self.total_wait_time = 0
        self.customers_served = 0
    
    def enqueue(self, customer):
        """
        Add customer to the end of queue
        Time Complexity: O(1)
        """
        self.items.append(customer)
    
    def dequeue(self):
        """
        Remove and return customer from front of queue
        Time Complexity: O(n) due to list pop(0), but acceptable for this use case
        """
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items.pop(0)
    
    def peek(self):
        """
        View the first customer without removing
        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items[0]
    
    def is_empty(self):
        """
        Check if queue is empty
        Time Complexity: O(1)
        """
        return len(self.items) == 0
    
    def size(self):
        """
        Get the number of customers in queue
        Time Complexity: O(1)
        """
        return len(self.items)
    
    def get_all(self):
        """
        Get all customers in queue
        Time Complexity: O(n)
        """
        return self.items.copy()
    
    def clear(self):
        """
        Clear all customers from the queue
        Time Complexity: O(1)
        """
        self.items = []
    
    def add_wait_time(self, wait_time):
        """Add wait time for analytics"""
        self.total_wait_time += wait_time
        self.customers_served += 1
    
    def get_average_wait_time(self):
        """Get average wait time for this queue"""
        if self.customers_served == 0:
            return 0
        return self.total_wait_time / self.customers_served
    
    def __str__(self):
        """String representation"""
        return f"Queue {self.queue_id}: {len(self.items)} customers"
    
    def __len__(self):
        """Length of queue"""
        return len(self.items)

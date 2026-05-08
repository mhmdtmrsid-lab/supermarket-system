"""
Stack Data Structure - Used for undo operations
Time Complexity: O(1) for all operations (push, pop, peek)
"""


class Stack:
    """Stack implementation using list (LIFO - Last In First Out)"""
    
    def __init__(self):
        self.items = []
    
    def push(self, item):
        """
        Add item to the top of stack
        Time Complexity: O(1)
        """
        self.items.append(item)
    
    def pop(self):
        """
        Remove and return the top item
        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items.pop()
    
    def peek(self):
        """
        View the top item without removing it
        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items[-1]
    
    def is_empty(self):
        """
        Check if stack is empty
        Time Complexity: O(1)
        """
        return len(self.items) == 0
    
    def size(self):
        """
        Get the size of stack
        Time Complexity: O(1)
        """
        return len(self.items)
    
    def get_all(self):
        """
        Get all items in the stack
        Time Complexity: O(n)
        """
        return self.items.copy()
    
    def clear(self):
        """
        Clear all items from the stack
        Time Complexity: O(1)
        """
        self.items = []
    
    def __str__(self):
        """String representation"""
        return str(self.items)
    
    def __len__(self):
        """Length of stack"""
        return len(self.items)

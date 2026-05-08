"""
Linked List Data Structure - Used for customer cart management
Time Complexity: O(1) insert/delete at head, O(n) at specific position
"""


class Node:
    """Node class for Linked List"""
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Linked List implementation for storing cart items"""
    
    def __init__(self):
        self.head = None
        self.size = 0
    
    def insert_at_head(self, data):
        """
        Insert element at the beginning
        Time Complexity: O(1)
        """
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1
    
    def insert_at_tail(self, data):
        """
        Insert element at the end
        Time Complexity: O(n)
        """
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            self.size += 1
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        self.size += 1
    
    def insert_at_position(self, data, position):
        """
        Insert element at specific position (0-indexed)
        Time Complexity: O(n)
        """
        if position < 0 or position > self.size:
            raise IndexError("Position out of range")
        
        if position == 0:
            self.insert_at_head(data)
            return
        
        new_node = Node(data)
        current = self.head
        for _ in range(position - 1):
            current = current.next
        
        new_node.next = current.next
        current.next = new_node
        self.size += 1
    
    def delete_at_head(self):
        """
        Delete element from the beginning
        Time Complexity: O(1)
        """
        if not self.head:
            raise IndexError("List is empty")
        
        data = self.head.data
        self.head = self.head.next
        self.size -= 1
        return data
    
    def delete_at_position(self, position):
        """
        Delete element at specific position
        Time Complexity: O(n)
        """
        if position < 0 or position >= self.size:
            raise IndexError("Position out of range")
        
        if position == 0:
            return self.delete_at_head()
        
        current = self.head
        for _ in range(position - 1):
            current = current.next
        
        data = current.next.data
        current.next = current.next.next
        self.size -= 1
        return data
    
    def search(self, value):
        """
        Search for a value in the list
        Time Complexity: O(n)
        Returns: True if found, False otherwise
        """
        current = self.head
        while current:
            if current.data == value:
                return True
            current = current.next
        return False
    
    def get_all(self):
        """
        Get all elements as a list
        Time Complexity: O(n)
        """
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result
    
    def clear(self):
        """
        Clear all elements from the list
        Time Complexity: O(1)
        """
        self.head = None
        self.size = 0
    
    def __len__(self):
        """Get length of the list"""
        return self.size
    
    def __str__(self):
        """String representation of the list"""
        return str(self.get_all())

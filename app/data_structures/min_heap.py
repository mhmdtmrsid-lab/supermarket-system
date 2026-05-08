"""
Min Heap Data Structure - Used for products near expiry and shortest queue
Time Complexity: O(log n) for insert and delete, O(1) for peek
"""


class MinHeap:
    """Min Heap implementation for finding shortest queue or nearest expiry"""
    
    def __init__(self):
        self.heap = []
    
    def _parent(self, index):
        """Get parent index"""
        return (index - 1) // 2
    
    def _left_child(self, index):
        """Get left child index"""
        return 2 * index + 1
    
    def _right_child(self, index):
        """Get right child index"""
        return 2 * index + 2
    
    def _swap(self, i, j):
        """Swap two elements"""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
    
    def _heapify_up(self, index):
        """
        Move element up to maintain heap property
        Time Complexity: O(log n)
        """
        while index > 0 and self.heap[index][1] < self.heap[self._parent(index)][1]:
            self._swap(index, self._parent(index))
            index = self._parent(index)
    
    def _heapify_down(self, index):
        """
        Move element down to maintain heap property
        Time Complexity: O(log n)
        """
        smallest = index
        left = self._left_child(index)
        right = self._right_child(index)
        
        if left < len(self.heap) and self.heap[left][1] < self.heap[smallest][1]:
            smallest = left
        
        if right < len(self.heap) and self.heap[right][1] < self.heap[smallest][1]:
            smallest = right
        
        if smallest != index:
            self._swap(index, smallest)
            self._heapify_down(smallest)
    
    def insert(self, item_id, priority):
        """
        Insert an item with its priority value (lower is better)
        Time Complexity: O(log n)
        """
        self.heap.append((item_id, priority))
        self._heapify_up(len(self.heap) - 1)
    
    def delete_min(self):
        """
        Remove and return the item with lowest priority
        Time Complexity: O(log n)
        """
        if not self.heap:
            raise IndexError("Heap is empty")
        
        if len(self.heap) == 1:
            return self.heap.pop()
        
        min_item = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._heapify_down(0)
        return min_item
    
    def peek_min(self):
        """
        Get the item with lowest priority without removing
        Time Complexity: O(1)
        """
        if not self.heap:
            raise IndexError("Heap is empty")
        return self.heap[0]
    
    def get_top_n(self, n):
        """
        Get top n items with lowest priority values
        Time Complexity: O(n log n)
        """
        temp_heap = self.heap.copy()
        result = []
        
        for _ in range(min(n, len(temp_heap))):
            if temp_heap:
                min_item = temp_heap[0]
                result.append(min_item)
                if len(temp_heap) == 1:
                    temp_heap.pop()
                else:
                    temp_heap[0] = temp_heap.pop()
                    self._heapify_down_temp(temp_heap, 0)
        
        return result
    
    def _heapify_down_temp(self, heap, index):
        """Helper for get_top_n"""
        smallest = index
        left = 2 * index + 1
        right = 2 * index + 2
        
        if left < len(heap) and heap[left][1] < heap[smallest][1]:
            smallest = left
        
        if right < len(heap) and heap[right][1] < heap[smallest][1]:
            smallest = right
        
        if smallest != index:
            heap[index], heap[smallest] = heap[smallest], heap[index]
            self._heapify_down_temp(heap, smallest)
    
    def is_empty(self):
        """Check if heap is empty"""
        return len(self.heap) == 0
    
    def size(self):
        """Get size of heap"""
        return len(self.heap)
    
    def update(self):
        """Rebuild heap from scratch"""
        old_heap = self.heap
        self.heap = []
        for item_id, priority in old_heap:
            self.insert(item_id, priority)
    
    def __str__(self):
        """String representation"""
        return str(self.heap)

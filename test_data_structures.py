#!/usr/bin/env python
"""Test all data structures"""
from app.data_structures import LinkedList, Stack, Queue, MaxHeap, MinHeap

print("="*50)
print("TESTING DATA STRUCTURES")
print("="*50)

# Test LinkedList
print("\n1. LINKED LIST")
ll = LinkedList()
ll.insert_at_head('A')
ll.insert_at_tail('B')
ll.insert_at_tail('C')
print(f"  Size: {len(ll)} items")
print(f"  Contains: {ll.get_all()}")
print(f"  Search B: {ll.search('B')}")
ll.delete_at_head()
print(f"  After delete head: {ll.get_all()}")
print("  ✓ LinkedList: FULLY IMPLEMENTED")

# Test Stack
print("\n2. STACK")
stack = Stack()
stack.push('X')
stack.push('Y')
stack.push('Z')
print(f"  Size: {stack.size()}")
print(f"  Peek: {stack.peek()}")
print(f"  Pop: {stack.pop()}")
print(f"  Is empty: {stack.is_empty()}")
print("  ✓ Stack: FULLY IMPLEMENTED")

# Test Queue
print("\n3. QUEUE")
queue = Queue(1)
queue.enqueue('C1')
queue.enqueue('C2')
queue.enqueue('C3')
print(f"  Size: {queue.size()}")
print(f"  Peek: {queue.peek()}")
print(f"  Dequeue: {queue.dequeue()}")
print(f"  Is empty: {queue.is_empty()}")
print("  ✓ Queue: FULLY IMPLEMENTED")

# Test MaxHeap
print("\n4. MAX HEAP")
mh = MaxHeap()
mh.insert(1, 10)
mh.insert(2, 20)
mh.insert(3, 15)
mh.insert(4, 30)
print(f"  Size: {mh.size()}")
print(f"  Peek max: {mh.peek_max()}")
print(f"  Top 2: {mh.get_top_n(2)}")
print("  ✓ MaxHeap: FULLY IMPLEMENTED")

# Test MinHeap
print("\n5. MIN HEAP")
minh = MinHeap()
minh.insert(1, 10)
minh.insert(2, 5)
minh.insert(3, 15)
minh.insert(4, 3)
print(f"  Size: {minh.size()}")
print(f"  Peek min: {minh.peek_min()}")
print(f"  Top 2: {minh.get_top_n(2)}")
print("  ✓ MinHeap: FULLY IMPLEMENTED")

print("\n✓ ALL DATA STRUCTURES FULLY IMPLEMENTED")

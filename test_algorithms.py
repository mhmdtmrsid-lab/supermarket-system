#!/usr/bin/env python
"""Test all algorithms"""
from app.algorithms import binary_search, merge_sort, quick_sort

print("="*50)
print("TESTING ALGORITHMS")
print("="*50)

# Test Binary Search
print("\n1. BINARY SEARCH")
sorted_arr = [10, 20, 30, 40, 50, 60, 70]
result = binary_search(sorted_arr, 40)
print(f"  Sorted array: {sorted_arr}")
print(f"  Search for 40: Index {result}")
assert result == 3, "Binary search failed"
result_not_found = binary_search(sorted_arr, 25)
print(f"  Search for 25 (not found): Index {result_not_found}")
assert result_not_found == -1, "Binary search not found test failed"
print("  ✓ Binary Search: FULLY IMPLEMENTED")

# Test Merge Sort
print("\n2. MERGE SORT")
unsorted_arr = [(5, 50), (2, 20), (8, 80), (1, 10), (9, 90)]
sorted_arr = merge_sort(unsorted_arr)
print(f"  Original: {unsorted_arr}")
print(f"  Sorted: {sorted_arr}")
assert sorted_arr == [(1, 10), (2, 20), (5, 50), (8, 80), (9, 90)], "Merge sort failed"
print("  ✓ Merge Sort: FULLY IMPLEMENTED")

# Test Quick Sort
print("\n3. QUICK SORT")
unsorted_arr = [(5, 50), (2, 20), (8, 80), (1, 10), (9, 90)]
sorted_arr = quick_sort(unsorted_arr)
print(f"  Original: {unsorted_arr}")
print(f"  Sorted: {sorted_arr}")
assert sorted_arr == [(1, 10), (2, 20), (5, 50), (8, 80), (9, 90)], "Quick sort failed"
print("  ✓ Quick Sort: FULLY IMPLEMENTED")

print("\n✓ ALL ALGORITHMS FULLY IMPLEMENTED")

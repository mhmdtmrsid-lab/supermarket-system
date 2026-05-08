"""
Searching Algorithms
Binary Search - O(log n)
"""


def binary_search(arr, target):
    """
    Binary search for a target in sorted array
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Args:
        arr: Sorted list of comparable elements
        target: Element to search for
    
    Returns:
        Index of target if found, -1 otherwise
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1


def binary_search_by_key(arr, target, key_func):
    """
    Binary search with custom key function (e.g., search by product name/barcode)
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Args:
        arr: Sorted list of objects
        target: Value to search for
        key_func: Function to extract comparable value from object
    
    Returns:
        Index of element if found, -1 otherwise
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        mid_value = key_func(arr[mid])
        
        if mid_value == target:
            return mid
        elif mid_value < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1


def linear_search(arr, target):
    """
    Linear search - used as fallback
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    for i, element in enumerate(arr):
        if element == target:
            return i
    return -1


def linear_search_by_key(arr, target, key_func):
    """
    Linear search with custom key function
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    for i, element in enumerate(arr):
        if key_func(element) == target:
            return i
    return -1

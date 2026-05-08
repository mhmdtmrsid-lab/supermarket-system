"""
Sorting Algorithms
1. Quick Sort - O(n log n) average, O(n^2) worst case
2. Merge Sort - O(n log n) guaranteed
"""


def quick_sort(arr, key_func=None):
    """
    Quick Sort Implementation
    Time Complexity: O(n log n) average, O(n^2) worst case
    Space Complexity: O(log n) - recursive call stack
    
    Args:
        arr: List to sort
        key_func: Optional function to extract sort key from objects
    
    Returns:
        Sorted list
    """
    if len(arr) <= 1:
        return arr
    
    arr_copy = arr.copy()
    
    def partition(low, high):
        """Partition array around pivot"""
        pivot_idx = (low + high) // 2
        pivot = arr_copy[pivot_idx][1] if key_func else arr_copy[pivot_idx]
        
        arr_copy[pivot_idx], arr_copy[high] = arr_copy[high], arr_copy[pivot_idx]
        store_idx = low
        
        for i in range(low, high):
            current_val = arr_copy[i][1] if key_func else arr_copy[i]
            if current_val < pivot:
                arr_copy[store_idx], arr_copy[i] = arr_copy[i], arr_copy[store_idx]
                store_idx += 1
        
        arr_copy[store_idx], arr_copy[high] = arr_copy[high], arr_copy[store_idx]
        return store_idx
    
    def quick_sort_helper(low, high):
        """Recursive helper"""
        if low < high:
            pi = partition(low, high)
            quick_sort_helper(low, pi - 1)
            quick_sort_helper(pi + 1, high)
    
    quick_sort_helper(0, len(arr_copy) - 1)
    return arr_copy


def merge_sort(arr, key_func=None):
    """
    Merge Sort Implementation
    Time Complexity: O(n log n) guaranteed
    Space Complexity: O(n) - temporary arrays
    
    Args:
        arr: List to sort
        key_func: Optional function to extract sort key from objects
    
    Returns:
        Sorted list
    """
    
    def merge(left, right):
        """Merge two sorted lists"""
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            left_val = left[i][1] if key_func else left[i]
            right_val = right[j][1] if key_func else right[j]
            
            if left_val <= right_val:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    def merge_sort_helper(arr_section):
        """Recursive helper"""
        if len(arr_section) <= 1:
            return arr_section
        
        mid = len(arr_section) // 2
        left = merge_sort_helper(arr_section[:mid])
        right = merge_sort_helper(arr_section[mid:])
        
        return merge(left, right)
    
    return merge_sort_helper(arr)


def sort_products_by_price(products):
    """Sort products by price using Quick Sort"""
    return quick_sort([(p.id, p.price) for p in products])


def sort_products_by_sales(products):
    """Sort products by sales count using Merge Sort (descending)"""
    sorted_items = merge_sort([(p.id, p.sales_count) for p in products])
    return sorted_items[::-1]  # Reverse for descending order


def sort_products_by_expiry(products):
    """Sort products by expiry date using Merge Sort"""
    return merge_sort([(p.id, p.expiry_days) for p in products])

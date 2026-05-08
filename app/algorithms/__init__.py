"""Algorithms module"""
from .searching import binary_search, binary_search_by_key, linear_search, linear_search_by_key
from .sorting import quick_sort, merge_sort, sort_products_by_price, sort_products_by_sales

__all__ = [
    'binary_search',
    'binary_search_by_key',
    'linear_search',
    'linear_search_by_key',
    'quick_sort',
    'merge_sort',
    'sort_products_by_price',
    'sort_products_by_sales'
]

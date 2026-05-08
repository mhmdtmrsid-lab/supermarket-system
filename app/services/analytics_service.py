"""Analytics Service"""
from app.algorithms import merge_sort


class AnalyticsService:
    """Service for analytics and reporting"""
    
    def __init__(self, inventory_service, checkout_service):
        self.inventory_service = inventory_service
        self.checkout_service = checkout_service
    
    def get_top_selling_products(self, n=5):
        """Get top n selling products"""
        return self.inventory_service.get_top_selling_products(n)
    
    def get_products_near_expiry(self, n=5):
        """Get products near expiry"""
        return self.inventory_service.get_products_near_expiry(n)
    
    def get_dashboard_stats(self):
        """Get all dashboard statistics"""
        inventory_stats = self.inventory_service.get_inventory_stats()
        checkout_stats = self.checkout_service.get_checkout_stats()
        
        return {
            'inventory': inventory_stats,
            'checkout': checkout_stats
        }
    
    def get_sales_report(self):
        """Get sales report"""
        transactions = self.checkout_service.get_all_transactions()
        completed = [t for t in transactions if t.status == 'completed']
        
        total_sales = len(completed)
        total_revenue = sum(t.total_amount for t in completed)
        
        if total_sales == 0:
            avg_transaction = 0
        else:
            avg_transaction = total_revenue / total_sales
        
        return {
            'total_sales': total_sales,
            'total_revenue': round(total_revenue, 2),
            'average_transaction': round(avg_transaction, 2),
            'transactions': [t.to_dict() for t in completed[:10]]  # Last 10
        }
    
    def get_inventory_report(self):
        """Get detailed inventory report"""
        products = self.inventory_service.get_all_products()
        
        total_products = len(products)
        total_items = sum(p.quantity for p in products)
        total_value = self.inventory_service.get_total_inventory_value()
        top_selling = self.get_top_selling_products(5)
        near_expiry = self.get_products_near_expiry(5)
        low_stock = self.inventory_service.get_low_stock_products()
        
        return {
            'total_products': total_products,
            'total_items': total_items,
            'total_value': round(total_value, 2),
            'top_selling': [p.to_dict() for p in top_selling],
            'near_expiry': [p.to_dict() for p in near_expiry],
            'low_stock': [p.to_dict() for p in low_stock]
        }
    
    def get_cashier_performance(self):
        """Get performance of each cashier"""
        cashier_stats = self.checkout_service.get_cashier_stats()
        return sorted(cashier_stats, key=lambda c: c['total_revenue'], reverse=True)
    
    def get_revenue_trend(self):
        """Get revenue trend from transactions"""
        transactions = self.checkout_service.get_all_transactions()
        completed = [t for t in transactions if t.status == 'completed']
        
        # Sort by date using Merge Sort
        sorted_transactions = merge_sort(
            [(t.id, t.timestamp.day) for t in completed],
            key_func=None
        )
        
        return {
            'total_transactions': len(completed),
            'daily_breakdown': len(completed),
            'recent_transactions': [t.to_dict() for t in completed[-5:]]
        }
    
    def get_product_performance(self, product_id):
        """Get performance metrics for a specific product"""
        product = self.inventory_service.get_product_by_id(product_id)
        if not product:
            return None
        
        return {
            'id': product.id,
            'name': product.name,
            'price': round(product.price, 2),
            'quantity': product.quantity,
            'sales_count': product.sales_count,
            'total_revenue': round(product.total_revenue, 2),
            'expiry_days': product.get_expiry_days(),
            'is_expired': product.is_expired(),
            'is_near_expiry': product.is_near_expiry()
        }
    
    def get_summary_report(self):
        """Get comprehensive summary report"""
        return {
            'dashboard': self.get_dashboard_stats(),
            'sales': self.get_sales_report(),
            'inventory': self.get_inventory_report(),
            'cashier_performance': self.get_cashier_performance()
        }

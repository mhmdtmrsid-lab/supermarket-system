"""Flask Application Factory"""
import os
from flask import Flask
from app.services import InventoryService, CheckoutService, AnalyticsService


def create_app():
    """Create and configure Flask application"""
    # Get the absolute path to the project root
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    template_folder = os.path.join(project_root, 'templates')
    static_folder = os.path.join(project_root, 'static')
    
    app = Flask(__name__, template_folder=template_folder, static_folder=static_folder)
    app.config['JSON_SORT_KEYS'] = False
    
    # Initialize services
    app.inventory_service = InventoryService()
    app.checkout_service = CheckoutService()
    app.analytics_service = AnalyticsService(app.inventory_service, app.checkout_service)
    
    # Register blueprints
    from app.routes import api_bp, web_bp
    app.register_blueprint(api_bp)
    app.register_blueprint(web_bp)
    
    return app

from . import marketplace_bp
from flask import jsonify, request
from models import db, Product

@marketplace_bp.route('/', methods=['GET'])
def get_products():
    """Get all products"""
    products = Product.query.filter_by(is_active=True).all()
    return jsonify([{
        'id': product.id,
        'name': product.name,
        'description': product.description,
        'price': product.price,
        'category': product.category,
        'quantity_available': product.quantity_available
    } for product in products]), 200

@marketplace_bp.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get a specific product by ID"""
    product = Product.query.get_or_404(product_id)
    return jsonify({
        'id': product.id,
        'name': product.name,
        'description': product.description,
        'price': product.price,
        'category': product.category,
        'quantity_available': product.quantity_available
    }), 200



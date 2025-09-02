from flask import Blueprint, jsonify, request
from models import db, User

auth_bp = Blueprint("auth", __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    """User login endpoint"""
    return jsonify({"message": "Login endpoint - not implemented yet"}), 200

@auth_bp.route('/register', methods=['POST'])
def register():
    """User registration endpoint"""
    return jsonify({"message": "Register endpoint - not implemented yet"}), 200

from flask import Blueprint, request, jsonify
from models import db, User

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

# Signup
@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.json
    if not data.get('username') or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Missing fields'}), 400
    
    # Check if user exists
    if User.query.filter((User.username==data['username']) | (User.email==data['email'])).first():
        return jsonify({'error': 'User already exists'}), 400
    
    user = User(
        username=data['username'],
        email=data['email']
    )
    user.set_password(data['password'])
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'message': 'User registered successfully'}), 201


# Login
@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    user = User.query.filter_by(username=data.get('username')).first()
    
    if user and user.check_password(data.get('password')):
        return jsonify({'message': 'Login successful', 'user_id': user.id}), 200
    return jsonify({'error': 'Invalid credentials'}), 401


from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from .models import add_user, find_user
from flask_jwt_extended import create_access_token


# Create a Blueprint for auth
auth_bp = Blueprint('auth',__name__)

#Register endpoint
@auth_bp.route('/register',methods=['POST'])
def register():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    if find_user(email):
        return jsonify({"message": "User already exists"}), 400
    password_hash = generate_password_hash(password)
    add_user(email, password_hash)
    return jsonify({"message:User registered successfully"}),201
    # For now, just return the data (mock)

    return jsonify({"message": "User registered successfully"})

# Login endpoint
@auth_bp.route('/login',methods=['POST'])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    user = find_user(email)
    if not user:
        return jsonify({"message": "User not found"}), 404
    if not check_password_hash(user["password_hash"], password):
        return jsonify({"message": "Invalid credentials"}), 401
    # create a JWT token using the email as identity
    access_token = create_access_token(identity=data.get('email'))

    return jsonify({
        'access_token': access_token
    }),200

    

    
    

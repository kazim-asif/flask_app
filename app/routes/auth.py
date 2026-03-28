from flask import Blueprint, request, jsonify, abort
from flask_jwt_extended import create_access_token

import re

from app import db
from app.repository.user import UserRepo
from app.tasks.mail_tasks import send_welcome_email

auth_bp = Blueprint('auth', __name__)

def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    
    # Validation logic
    required = ['username', 'email', 'password']
    if not all(k in data for k in required):
        abort(400, description="Missing fields")

    if len(data['password']) < 8:
        abort(400, description="Password must be at least 8 characters")
    
    if UserRepo.get_by_email(data['email']):
        abort(409, description="Email already registered")

    new_user = UserRepo.create_user(data['username'], data['email'], data['password'], data.get('role'))

    # Trigger the task asynchronously
    task = send_welcome_email.delay(new_user.email)

    return jsonify({"message": "User created successfully", "task_id": task.id}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    user = UserRepo.verify_credentials(data.get('username'), data.get('password'))

    additional_fields = {"role": user.role, "id": user.id}

    if user:
        access_token = create_access_token(identity=str(user.email), additional_claims = additional_fields)
        return jsonify(message="Login successful", username=user.username, access_token=access_token), 200
    
    return abort(401, description="Invalid username or password")
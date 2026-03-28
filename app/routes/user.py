from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity, get_jwt

from app.repository.user import UserRepo

user_bp = Blueprint('user', __name__)

@user_bp.route('/me', methods=['GET'])
def get_profile():
    current_user = get_jwt_identity()
    claims = get_jwt()

    return jsonify(
        user_email=current_user,
        user_id=claims['id'],
        user_role=claims['role']
    ), 200

@user_bp.route('/list', methods=['GET'])
def list_users():

    page = request.args.get('page', default=1, type=int)
    size = request.args.get('size', default=10, type=int)
    role_filter = request.args.get('role')
    
    users = UserRepo.get_users_paginated(page=page, size=size, role=role_filter)
    return jsonify(
        [user.to_dict() for user in users]
    ), 200

from app import celery_app
from celery.result import AsyncResult

@user_bp.route('/task-status/<task_id>', methods=['GET'])
def get_status(task_id):
    # This looks into Redis for the result
    result = AsyncResult(task_id, app=celery_app)
    return jsonify({
        "task_id": task_id,
        "status": result.status, # PENDING, SUCCESS, FAILURE
        "result": result.result if result.ready() else None
    })
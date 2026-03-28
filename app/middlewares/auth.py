from flask import request, jsonify, abort
from flask_jwt_extended import verify_jwt_in_request
from flask_jwt_extended.exceptions import NoAuthorizationError

def register_middleware(app):
    @app.before_request
    def check_jwt_authentication():
        # List of endpoint names to skip (Public Routes)
        # Note: endpoint names are usually 'blueprint_name.function_name'
        public_endpoints = ['auth.login', 'auth.signup', 'static']
        
        if request.endpoint in public_endpoints or request.method == 'OPTIONS':
            return None

        try:
            # This triggers the JWT validation globally
            verify_jwt_in_request()
        except Exception as e:
            # If token is missing or invalid, return 401
            return abort(401, description="Authentication required")
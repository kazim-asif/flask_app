from app.models.user import User
from app import db

class UserRepo:
    @staticmethod
    def get_by_email(email):
        return User.query.filter_by(email=email).first()

    @staticmethod
    def get_by_username(username):
        return User.query.filter_by(username=username).first()

    @staticmethod
    def create_user(username, email, password, role):
        new_user = User(username=username, email=email, role=role)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        return new_user
    
    @staticmethod
    def verify_credentials(username, provided_password):
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(provided_password):
            return user
            
        return None

    @staticmethod
    def get_users_paginated(page=1, size=10, role=None):
        query = User.query
        if role:
            query = query.filter_by(role=role)
        
        # Returns a Pagination object
        return query.paginate(page=page, per_page=size, error_out=False)
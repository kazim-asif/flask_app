from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from config import DevelopmentConfig

from app.celery_app import make_celery


db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()
celery_app = None

def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)

    # Configuration
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # Initialize Celery with App Context
    global celery_app
    celery_app = make_celery(app)

    with app.app_context():
        from app.routes.auth import auth_bp
        from app.routes.user import user_bp
        from app.errors import register_error_handlers
        from app.middlewares.auth import register_middleware

        app.register_blueprint(auth_bp, url_prefix='/auth')
        app.register_blueprint(user_bp, url_prefix='/user')
        
        #register error handler
        register_error_handlers(app)

        # Register the middleware hook
        register_middleware(app)

    #     # Create tables if they don't exist
    #     db.create_all()

    return app
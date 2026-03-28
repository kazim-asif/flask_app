import logging
from logging.handlers import RotatingFileHandler

def setup_logger(app):
    # Rotate log files when they reach 10MB, keep last 5
    file_handler = RotatingFileHandler('logs/app.log', maxBytes=10*1024*1024, backupCount=5)
    
    # Standard format: Time - Level - Module - Message
    formatter = logging.Formatter(
        '%(asctime)s %(levelname)s [in %(pathname)s:%(lineno)d]: %(message)s'
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.INFO)
    
    app.logger.addHandler(file_handler)
    app.logger.info('Flask App Startup - Logging Initialized')
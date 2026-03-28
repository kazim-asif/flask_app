from flask import jsonify

def register_error_handlers(app):
    @app.errorhandler(400)
    def bad_request(e):
        return jsonify(error=str(e.description)), 400

    @app.errorhandler(401)
    def handle_401(e):
        return jsonify(error=str(e.description)), 401

    @app.errorhandler(404)
    def resource_not_found(e):
        return jsonify(error="Resource not found"), 404
    
    @app.errorhandler(409)
    def handle_409(e):
        return jsonify(error=str(e.description)), 409

    @app.errorhandler(500)
    def internal_error(e):
        return jsonify(error="An unexpected internal server error occurred"), 500
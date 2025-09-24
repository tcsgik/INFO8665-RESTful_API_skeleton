# ml_service.py
from flask import Flask, jsonify

class MLService:
    def get_service(self):
        return jsonify({"message": "Service is running."}), 200

def create_app():
    app = Flask(__name__)
    service = MLService()

    @app.route('/service', methods=['GET'])
    def service_endpoint():
        return service.get_service()

    return app

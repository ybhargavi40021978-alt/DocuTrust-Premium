"""
DocuTrust-Premium Backend Application
"""
from flask import Flask
from flask_cors import CORS
from flask_socketio import SocketIO
from .config import Config
from .database import init_db

socketio = SocketIO(cors_allowed_origins="*")

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Enable CORS for all routes with proper configuration
    CORS(app, resources={
        r"/*": {
            "origins": ["http://localhost:5000", "http://127.0.0.1:5000", "http://localhost:8000", "*"],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    socketio.init_app(app, cors_allowed_origins="*")
    
    # Initialize database
    init_db(app)
    
    # Register blueprints
    from .api.routes import api_bp
    app.register_blueprint(api_bp, url_prefix='/api')
    
    return app
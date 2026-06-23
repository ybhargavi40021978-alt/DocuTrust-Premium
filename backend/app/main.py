"""
Main application entry point
"""
import os
from flask import send_from_directory
from . import create_app, socketio
from .config import Config

app = create_app()

# Serve frontend files
@app.route('/')
def serve_index():
    """Serve the main frontend page"""
    return send_from_directory('../../frontend', 'index.html')

@app.route('/<path:path>')
def serve_frontend(path):
    """Serve frontend static files"""
    # Check if the file exists in frontend directory
    frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '..', 'frontend')
    if os.path.exists(os.path.join(frontend_path, path)):
        return send_from_directory(frontend_path, path)
    return "File not found", 404

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    socketio.run(app, host='0.0.0.0', port=port, debug=Config.DEBUG)
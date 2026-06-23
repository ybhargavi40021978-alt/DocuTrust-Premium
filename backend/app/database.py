"""
Database initialization and utilities
"""
import os
from flask_sqlalchemy import SQLAlchemy
from .models import db

def init_db(app):
    """Initialize database with app context"""
    app.config['SQLALCHEMY_DATABASE_URI'] = app.config.get('DATABASE_URL', 'sqlite:///docutrust.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)
    
    with app.app_context():
        db.create_all()
    
    return db

def get_db():
    """Get database instance"""
    return db
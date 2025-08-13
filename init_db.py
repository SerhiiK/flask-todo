"""
Database initialization script
Run this to create the database and tables
"""
from flask import Flask
from models import db
from config import Config

def init_database():
    """Initialize the database with tables"""
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database initialized successfully!")

if __name__ == '__main__':
    init_database()

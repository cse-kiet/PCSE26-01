"""
Initialization script to run database migrations and setup on startup
"""
from app import app, db
from flask_migrate import upgrade
import os

def init_database():
    """Initialize database with migrations"""
    with app.app_context():
        try:
            # Run migrations
            print("Running database migrations...")
            upgrade()
            print("Database migrations completed successfully!")
            
            # Create tables if they don't exist
            db.create_all()
            print("Database tables created/verified!")
            
        except Exception as e:
            print(f"Error during database initialization: {str(e)}")
            # Don't raise - let the app continue even if migrations fail
            # This allows the app to start even if DB is already initialized

if __name__ == "__main__":
    init_database()

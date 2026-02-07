"""
Initialization script to run database migrations and setup on startup
"""
import os
import sys

def init_database():
    """Initialize database with migrations"""
    try:
        # Import after setting up the path
        from app import app, db
        
        with app.app_context():
            try:
                # First, try to run migrations using Flask-Migrate
                print("=" * 50)
                print("Attempting to run database migrations...")
                print("=" * 50)
                
                from flask_migrate import upgrade
                upgrade()
                print("✓ Database migrations completed successfully!")
                
            except Exception as migration_error:
                print(f"⚠ Migration error: {str(migration_error)}")
                print("Falling back to db.create_all()...")
                
                try:
                    # Fallback: Create all tables directly
                    db.create_all()
                    print("✓ Database tables created successfully using db.create_all()!")
                except Exception as create_error:
                    print(f"✗ Error creating tables: {str(create_error)}")
                    print("WARNING: Database may not be properly initialized!")
                    # Don't exit - let the app try to start anyway
            
            # Verify tables were created
            try:
                from sqlalchemy import inspect
                inspector = inspect(db.engine)
                tables = inspector.get_table_names()
                print(f"\n✓ Database initialized with {len(tables)} tables: {', '.join(tables)}")
            except Exception as e:
                print(f"⚠ Could not verify tables: {str(e)}")
            
            print("=" * 50)
            print("Database initialization complete!")
            print("=" * 50)
            
    except Exception as e:
        print(f"✗ CRITICAL ERROR during database initialization: {str(e)}")
        print("The application will attempt to start, but database operations may fail.")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    init_database()


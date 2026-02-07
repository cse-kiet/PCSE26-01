"""
Initialization script to create database tables on startup
This bypasses migrations and directly creates tables using SQLAlchemy
"""
import os
import sys

def init_database():
    """Initialize database by creating all tables"""
    print("=" * 60)
    print("STARTING DATABASE INITIALIZATION")
    print("=" * 60)
    
    try:
        # Import Flask app and database
        from app import app, db
        
        with app.app_context():
            print("\n📊 Checking database connection...")
            
            # Test database connection
            try:
                db.engine.connect()
                print("✓ Database connection successful!")
            except Exception as conn_error:
                print(f"✗ Database connection failed: {str(conn_error)}")
                print("⚠ WARNING: App will start but database operations will fail!")
                return
            
            # Drop all tables first (fresh start)
            print("\n🗑️  Dropping existing tables (if any)...")
            try:
                db.drop_all()
                print("✓ Existing tables dropped")
            except Exception as drop_error:
                print(f"⚠ Could not drop tables: {str(drop_error)}")
            
            # Create all tables
            print("\n🏗️  Creating database tables...")
            try:
                db.create_all()
                print("✓ All tables created successfully!")
            except Exception as create_error:
                print(f"✗ Error creating tables: {str(create_error)}")
                import traceback
                traceback.print_exc()
                return
            
            # Verify tables were created
            print("\n🔍 Verifying tables...")
            try:
                from sqlalchemy import inspect
                inspector = inspect(db.engine)
                tables = inspector.get_table_names()
                
                if tables:
                    print(f"✓ Successfully created {len(tables)} tables:")
                    for table in tables:
                        print(f"   - {table}")
                else:
                    print("✗ No tables found! Database initialization may have failed.")
                    
            except Exception as verify_error:
                print(f"⚠ Could not verify tables: {str(verify_error)}")
            
            print("\n" + "=" * 60)
            print("DATABASE INITIALIZATION COMPLETE!")
            print("=" * 60 + "\n")
            
    except Exception as e:
        print(f"\n✗ CRITICAL ERROR: {str(e)}")
        print("The application will attempt to start anyway.")
        import traceback
        traceback.print_exc()
        print("\n" + "=" * 60 + "\n")

if __name__ == "__main__":
    init_database()


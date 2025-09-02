#!/usr/bin/env python3
"""
Database initialization script for AgriConnect
This script creates the MySQL database and all tables
"""

import os
import sys
from app import create_app
from models import db

def init_database():
    """Initialize the database and create all tables"""
    app = create_app()
    
    with app.app_context():
        try:
            # Create all tables
            db.create_all()
            print("✅ Database tables created successfully!")
            
            # List all tables
            from sqlalchemy import inspect
            inspector = inspect(db.engine)
            tables = inspector.get_table_names()
            print(f"📋 Created tables: {', '.join(tables)}")
            
        except Exception as e:
            print(f"❌ Error creating database tables: {e}")
            print("\n🔧 Troubleshooting tips:")
            print("1. Make sure MySQL server is running")
            print("2. Check your MySQL credentials in config.py")
            print("3. Ensure the database 'agriconnect' exists")
            print("4. Verify MySQL user has CREATE privileges")
            sys.exit(1)

if __name__ == "__main__":
    print("🚀 Initializing AgriConnect Database...")
    init_database()



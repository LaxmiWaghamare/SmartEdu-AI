#!/usr/bin/env python3
"""
Test Database Connection
This script tests the database connection and verifies tables
"""

import sqlite3
from pathlib import Path

def test_database():
    """Test the database connection and tables"""
    print("🧪 Testing database connection...")
    
    # Database file path
    db_path = Path("instance/smartedu_ai.db")
    
    if not db_path.exists():
        print("❌ Database file not found!")
        return False
    
    try:
        # Connect to database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        print("✅ Database connection successful!")
        
        # Get list of tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        print(f"📊 Found {len(tables)} tables:")
        for table in tables:
            print(f"   - {table[0]}")
        
        # Test user count
        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]
        print(f"👥 Users in database: {user_count}")
        
        # Test sample user data
        cursor.execute("SELECT username, email, role FROM users LIMIT 3")
        users = cursor.fetchall()
        
        print("👤 Sample users:")
        for user in users:
            print(f"   - {user[0]} ({user[1]}) - {user[2]}")
        
        # Test table structure
        print("\n🔍 Table structures:")
        
        for table in tables:
            table_name = table[0]
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            print(f"\n{table_name}:")
            for col in columns:
                print(f"   - {col[1]} ({col[2]})")
        
        conn.close()
        print("\n🎉 Database test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

if __name__ == '__main__':
    success = test_database()
    if success:
        print("\n✅ Database is working correctly!")
    else:
        print("\n❌ Database has issues!") 
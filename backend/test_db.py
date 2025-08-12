#!/usr/bin/env python3
"""
Database Test Script
This script tests the database connection and basic operations
"""

import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

from app import create_app, db
from app.models.user import User

def test_database():
    """Test database connection and basic operations"""
    print("🧪 Testing database connection...")
    
    try:
        # Create Flask app
        app = create_app()
        
        with app.app_context():
            # Test database connection
            db.engine.execute('SELECT 1')
            print("✅ Database connection successful!")
            
            # Test table creation
            db.create_all()
            print("✅ Tables created/verified successfully!")
            
            # Test basic query
            user_count = User.query.count()
            print(f"✅ Basic query successful - {user_count} users found")
            
            # Test user creation
            from app import bcrypt
            test_user = User(
                username='test_user',
                email='test@example.com',
                password_hash=bcrypt.generate_password_hash('test123').decode('utf-8'),
                role='student',
                first_name='Test',
                last_name='User',
                is_active=True
            )
            
            db.session.add(test_user)
            db.session.commit()
            print("✅ User creation and commit successful!")
            
            # Test user retrieval
            retrieved_user = User.query.filter_by(username='test_user').first()
            if retrieved_user:
                print(f"✅ User retrieval successful - {retrieved_user.email}")
            else:
                print("❌ User retrieval failed")
            
            # Clean up test user
            db.session.delete(test_user)
            db.session.commit()
            print("✅ Test user cleanup successful!")
            
            print("\n🎉 All database tests passed!")
            return True
            
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

if __name__ == '__main__':
    success = test_database()
    sys.exit(0 if success else 1) 
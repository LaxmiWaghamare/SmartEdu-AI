#!/usr/bin/env python3
"""
Test Flask Database Connection
This script tests if Flask can connect to the database using the models
"""

import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

def test_flask_db():
    """Test Flask database connection"""
    print("🧪 Testing Flask database connection...")
    
    try:
        # Import Flask app components
        from app import create_app, db
        from app.models.user import User
        
        print("✅ Flask imports successful!")
        
        # Create Flask app
        app = create_app()
        print("✅ Flask app created successfully!")
        
        with app.app_context():
            # Test database connection
            db.engine.execute('SELECT 1')
            print("✅ Database connection through Flask successful!")
            
            # Test model query
            user_count = User.query.count()
            print(f"✅ Model query successful - {user_count} users found")
            
            # Test specific user query
            admin_user = User.query.filter_by(username='admin').first()
            if admin_user:
                print(f"✅ User model working - Admin: {admin_user.email}")
            else:
                print("❌ User model query failed")
            
            print("\n🎉 Flask database test completed successfully!")
            return True
            
    except Exception as e:
        print(f"❌ Flask database test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = test_flask_db()
    if success:
        print("\n✅ Flask can connect to the database!")
    else:
        print("\n❌ Flask database connection has issues!") 
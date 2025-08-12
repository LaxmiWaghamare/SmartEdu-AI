#!/usr/bin/env python3
"""
Database Setup Script for SmartEdu AI Chatbot
This script will:
1. Create the database
2. Create all tables
3. Insert initial data
4. Set up indexes
"""

import os
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

from app import create_app, db
from app.models.user import User, UserRole
from app.models.attendance import Attendance
from app.models.chat import ChatMessage
from app.models.event import Event
from app.models.marks import Marks
from app.models.notification import Notification

def setup_database():
    """Main function to set up the database"""
    print("🚀 Starting database setup...")
    
    # Create Flask app
    app = create_app()
    
    with app.app_context():
        try:
            # Create database directory if it doesn't exist
            db_path = Path(app.config['SQLALCHEMY_DATABASE_URI'].replace('sqlite:///', ''))
            db_dir = db_path.parent
            db_dir.mkdir(exist_ok=True)
            
            print("📁 Database directory created/verified")
            
            # Create all tables
            print("🔨 Creating database tables...")
            db.create_all()
            print("✅ All tables created successfully!")
            
            # Create indexes for better performance
            print("📊 Creating database indexes...")
            create_indexes()
            print("✅ Indexes created successfully!")
            
            # Insert initial data
            print("📝 Inserting initial data...")
            insert_initial_data()
            print("✅ Initial data inserted successfully!")
            
            print("🎉 Database setup completed successfully!")
            print(f"📊 Database file: {db_path}")
            
        except Exception as e:
            print(f"❌ Error during database setup: {e}")
            sys.exit(1)

def create_indexes():
    """Create database indexes for better performance"""
    try:
        # Create indexes on commonly queried fields
        db.engine.execute('CREATE INDEX IF NOT EXISTS idx_user_email ON user (email)')
        db.engine.execute('CREATE INDEX IF NOT EXISTS idx_user_username ON user (username)')
        db.engine.execute('CREATE INDEX IF NOT EXISTS idx_user_role ON user (role)')
        db.engine.execute('CREATE INDEX IF NOT EXISTS idx_chat_user_id ON chat (user_id)')
        db.engine.execute('CREATE INDEX IF NOT EXISTS idx_attendance_user_id ON attendance (user_id)')
        db.engine.execute('CREATE INDEX IF NOT EXISTS idx_marks_user_id ON marks (user_id)')
        db.engine.execute('CREATE INDEX IF NOT EXISTS idx_notification_user_id ON notification (user_id)')
    except Exception as e:
        print(f"⚠️ Warning: Could not create some indexes: {e}")

def insert_initial_data():
    """Insert initial data into the database"""
    try:
        # Check if admin user already exists
        admin_user = User.query.filter_by(role='admin').first()
        if not admin_user:
            from app import bcrypt
            admin_user = User(
                username='admin',
                email='admin@smartedu.com',
                password='admin123',
                role=UserRole.ADMIN,
                first_name='Admin',
                last_name='User',
                is_active=True
            )
            db.session.add(admin_user)
            
            # Create a sample student user
            student_user = User(
                username='student1',
                email='student1@smartedu.com',
                password='student123',
                role=UserRole.STUDENT,
                first_name='John',
                last_name='Doe',
                is_active=True
            )
            db.session.add(student_user)
            
            # Create a sample teacher user
            teacher_user = User(
                username='teacher1',
                email='teacher1@smartedu.com',
                password='teacher123',
                role=UserRole.TEACHER,
                first_name='Jane',
                last_name='Smith',
                is_active=True
            )
            db.session.add(teacher_user)
            
            db.session.commit()
            print("👥 Sample users created:")
            print("   - Admin: admin@smartedu.com / admin123")
            print("   - Student: student1@smartedu.com / student123")
            print("   - Teacher: teacher1@smartedu.com / teacher123")
        else:
            print("👥 Admin user already exists")
            
    except Exception as e:
        print(f"⚠️ Warning: Could not insert initial data: {e}")

def verify_database():
    """Verify that the database is working correctly"""
    print("🔍 Verifying database...")
    
    try:
        # Test basic queries
        user_count = User.query.count()
        print(f"✅ Database verification successful - {user_count} users found")
        return True
    except Exception as e:
        print(f"❌ Database verification failed: {e}")
        return False

if __name__ == '__main__':
    setup_database()
    
    # Verify the database
    if verify_database():
        print("\n🎯 Database is ready to use!")
        print("💡 You can now run the Flask application with: python run.py")
    else:
        print("\n❌ Database setup failed!")
        sys.exit(1) 
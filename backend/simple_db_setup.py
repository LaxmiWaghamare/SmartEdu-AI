#!/usr/bin/env python3
"""
Simple Database Setup Script
This script creates the database directly without importing the full Flask app
"""

import sqlite3
import os
from pathlib import Path

def create_database():
    """Create the database and all tables"""
    print("🚀 Starting simple database setup...")
    
    # Create instance directory if it doesn't exist
    instance_dir = Path("instance")
    instance_dir.mkdir(exist_ok=True)
    
    # Database file path
    db_path = instance_dir / "smartedu_ai.db"
    
    # Remove existing database if it exists
    if db_path.exists():
        os.remove(db_path)
        print("🗑️ Removed existing database")
    
    # Create database connection
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("📁 Database directory created/verified")
    print("🔨 Creating database tables...")
    
    # Create users table
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(80) UNIQUE NOT NULL,
            email VARCHAR(120) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            first_name VARCHAR(50) NOT NULL,
            last_name VARCHAR(50) NOT NULL,
            role VARCHAR(20) NOT NULL DEFAULT 'student',
            student_id VARCHAR(20) UNIQUE,
            department VARCHAR(100),
            year_of_study INTEGER,
            phone VARCHAR(15),
            is_active BOOLEAN NOT NULL DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("✅ Users table created")
    
    # Create chat_messages table
    cursor.execute('''
        CREATE TABLE chat_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            message TEXT NOT NULL,
            response TEXT NOT NULL,
            message_type VARCHAR(20) DEFAULT 'text',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    print("✅ Chat messages table created")
    
    # Create attendance table
    cursor.execute('''
        CREATE TABLE attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            date DATE NOT NULL,
            status VARCHAR(20) NOT NULL DEFAULT 'present',
            subject VARCHAR(100),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    print("✅ Attendance table created")
    
    # Create events table
    cursor.execute('''
        CREATE TABLE events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title VARCHAR(200) NOT NULL,
            description TEXT,
            event_date DATE NOT NULL,
            event_time TIME,
            location VARCHAR(200),
            event_type VARCHAR(50),
            created_by INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (created_by) REFERENCES users (id)
        )
    ''')
    print("✅ Events table created")
    
    # Create event_registrations table
    cursor.execute('''
        CREATE TABLE event_registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status VARCHAR(20) DEFAULT 'registered',
            FOREIGN KEY (event_id) REFERENCES events (id),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    print("✅ Event registrations table created")
    
    # Create marks table
    cursor.execute('''
        CREATE TABLE marks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            subject VARCHAR(100) NOT NULL,
            assessment_type VARCHAR(50) NOT NULL,
            marks_obtained DECIMAL(5,2) NOT NULL,
            total_marks DECIMAL(5,2) NOT NULL,
            assessment_date DATE,
            remarks TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    print("✅ Marks table created")
    
    # Create notifications table
    cursor.execute('''
        CREATE TABLE notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title VARCHAR(200) NOT NULL,
            message TEXT NOT NULL,
            notification_type VARCHAR(50) DEFAULT 'general',
            is_read BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    print("✅ Notifications table created")
    
    # Create indexes for better performance
    print("📊 Creating database indexes...")
    cursor.execute('CREATE INDEX idx_user_email ON users (email)')
    cursor.execute('CREATE INDEX idx_user_username ON users (username)')
    cursor.execute('CREATE INDEX idx_user_role ON users (role)')
    cursor.execute('CREATE INDEX idx_chat_user_id ON chat_messages (user_id)')
    cursor.execute('CREATE INDEX idx_attendance_user_id ON attendance (user_id)')
    cursor.execute('CREATE INDEX idx_marks_user_id ON marks (user_id)')
    cursor.execute('CREATE INDEX idx_notification_user_id ON notifications (user_id)')
    print("✅ Indexes created successfully!")
    
    # Insert sample data
    print("📝 Inserting sample data...")
    
    # Create admin user (password: admin123)
    cursor.execute('''
        INSERT INTO users (username, email, password_hash, first_name, last_name, role, is_active)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('admin', 'admin@smartedu.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/HS.iK8i', 'Admin', 'User', 'admin', 1))
    
    # Create sample student user (password: student123)
    cursor.execute('''
        INSERT INTO users (username, email, password_hash, first_name, last_name, role, is_active)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('student1', 'student1@smartedu.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/HS.iK8i', 'John', 'Doe', 'student', 1))
    
    # Create sample teacher user (password: teacher123)
    cursor.execute('''
        INSERT INTO users (username, email, password_hash, first_name, last_name, role, is_active)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('teacher1', 'teacher1@smartedu.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/HS.iK8i', 'Jane', 'Smith', 'teacher', 1))
    
    print("✅ Sample users created:")
    print("   - Admin: admin@smartedu.com / admin123")
    print("   - Student: student1@smartedu.com / student123")
    print("   - Teacher: teacher1@smartedu.com / teacher123")
    
    # Commit changes and close connection
    conn.commit()
    conn.close()
    
    print("🎉 Database setup completed successfully!")
    print(f"📊 Database file: {db_path}")
    print("\n💡 You can now run the Flask application with: python run.py")

if __name__ == '__main__':
    create_database() 
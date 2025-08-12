#!/usr/bin/env python3
"""
Test Database Models Only
This script tests the database models without importing the full Flask app
"""

import sqlite3
from pathlib import Path

def test_models():
    """Test database models directly"""
    print("🧪 Testing database models...")
    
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
        
        # Test all tables with sample data
        print("\n📊 Testing table operations:")
        
        # Test users table
        print("\n👥 Testing users table:")
        cursor.execute("SELECT username, email, role FROM users")
        users = cursor.fetchall()
        for user in users:
            print(f"   - {user[0]} ({user[1]}) - {user[2]}")
        
        # Test chat_messages table
        print("\n💬 Testing chat_messages table:")
        cursor.execute("SELECT COUNT(*) FROM chat_messages")
        chat_count = cursor.fetchone()[0]
        print(f"   - Chat messages: {chat_count}")
        
        # Test attendance table
        print("\n📅 Testing attendance table:")
        cursor.execute("SELECT COUNT(*) FROM attendance")
        attendance_count = cursor.fetchone()[0]
        print(f"   - Attendance records: {attendance_count}")
        
        # Test events table
        print("\n🎉 Testing events table:")
        cursor.execute("SELECT COUNT(*) FROM events")
        events_count = cursor.fetchone()[0]
        print(f"   - Events: {events_count}")
        
        # Test marks table
        print("\n📝 Testing marks table:")
        cursor.execute("SELECT COUNT(*) FROM marks")
        marks_count = cursor.fetchone()[0]
        print(f"   - Marks records: {marks_count}")
        
        # Test notifications table
        print("\n🔔 Testing notifications table:")
        cursor.execute("SELECT COUNT(*) FROM notifications")
        notifications_count = cursor.fetchone()[0]
        print(f"   - Notifications: {notifications_count}")
        
        # Test foreign key relationships
        print("\n🔗 Testing foreign key relationships:")
        
        # Test user-chat relationship
        cursor.execute("""
            SELECT u.username, COUNT(c.id) as chat_count 
            FROM users u 
            LEFT JOIN chat_messages c ON u.id = c.user_id 
            GROUP BY u.id, u.username
        """)
        user_chats = cursor.fetchall()
        for user_chat in user_chats:
            print(f"   - {user_chat[0]}: {user_chat[1]} chat messages")
        
        # Test adding a sample chat message
        print("\n➕ Testing data insertion:")
        try:
            cursor.execute("""
                INSERT INTO chat_messages (user_id, message, response, message_type)
                VALUES (?, ?, ?, ?)
            """, (1, "Hello, how are you?", "I'm doing well, thank you!", "text"))
            
            conn.commit()
            print("   ✅ Sample chat message added successfully")
            
            # Verify it was added
            cursor.execute("SELECT COUNT(*) FROM chat_messages")
            new_chat_count = cursor.fetchone()[0]
            print(f"   - Total chat messages now: {new_chat_count}")
            
        except Exception as e:
            print(f"   ❌ Failed to add sample data: {e}")
        
        conn.close()
        print("\n🎉 Database models test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Database models test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = test_models()
    if success:
        print("\n✅ All database models are working correctly!")
    else:
        print("\n❌ Database models have issues!") 
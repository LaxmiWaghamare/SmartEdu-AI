from app import create_app, db
from app.models.user import User
from app.models.attendance import Attendance
from app.models.chat import Chat
from app.models.event import Event
from app.models.marks import Marks
from app.models.notification import Notification

def init_database():
    """Initialize the database and create all tables"""
    app = create_app()
    
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database tables created successfully!")
        
        # Create a default admin user if none exists
        admin_user = User.query.filter_by(role='admin').first()
        if not admin_user:
            from app import bcrypt
            admin_user = User(
                username='admin',
                email='admin@smartedu.com',
                password_hash=bcrypt.generate_password_hash('admin123').decode('utf-8'),
                role='admin',
                first_name='Admin',
                last_name='User'
            )
            db.session.add(admin_user)
            db.session.commit()
            print("Default admin user created!")
        
        print("Database initialization completed!")

if __name__ == '__main__':
    init_database() 
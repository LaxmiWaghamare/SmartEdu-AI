from app import create_app, db
from app.models import User, UserRole, ChatMessage, Notification, Event, EventRegistration, Marks, Attendance

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {
        'db': db,
        'User': User,
        'UserRole': UserRole,
        'ChatMessage': ChatMessage,
        'Notification': Notification,
        'Event': Event,
        'EventRegistration': EventRegistration,
        'Marks': Marks,
        'Attendance': Attendance
    }

if __name__ == '__main__':
    with app.app_context():
        # Create all database tables
        db.create_all()
        
        # Create admin user if it doesn't exist
        admin_user = User.query.filter_by(username='admin').first()
        if not admin_user:
            admin_user = User(
                username='admin',
                email='admin@smartedu-ai.com',
                password='admin123',
                first_name='Admin',
                last_name='User',
                role=UserRole.ADMIN
            )
            db.session.add(admin_user)
            db.session.commit()
            print("Admin user created: admin/admin123")
    
    app.run(debug=True, host='0.0.0.0', port=5000) 
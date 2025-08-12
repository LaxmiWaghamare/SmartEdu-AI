from flask_migrate import Migrate, upgrade, downgrade
from app import create_app, db

def run_migrations():
    """Run database migrations"""
    app = create_app()
    migrate = Migrate(app, db)
    
    with app.app_context():
        try:
            # Run all pending migrations
            upgrade()
            print("Database migrations completed successfully!")
        except Exception as e:
            print(f"Migration error: {e}")
            print("Trying to create tables directly...")
            try:
                db.create_all()
                print("Tables created successfully!")
            except Exception as e2:
                print(f"Error creating tables: {e2}")

if __name__ == '__main__':
    run_migrations() 
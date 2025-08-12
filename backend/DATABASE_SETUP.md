# Database Setup Guide for SmartEdu AI Chatbot

This guide will help you set up the database for the SmartEdu AI Chatbot application.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Quick Setup

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Set Up the Database

Run the main database setup script:

```bash
python setup_database.py
```

This script will:

- Create the SQLite database file
- Create all necessary tables
- Set up database indexes
- Insert sample data
- Create default admin user

### 3. Verify the Setup

Test that everything is working:

```bash
python test_db.py
```

## Manual Setup (Alternative)

If you prefer to set up the database manually:

### 1. Initialize Database

```bash
python init_db.py
```

### 2. Run Migrations (if using Flask-Migrate)

```bash
python migrate_db.py
```

## Database Structure

The application uses the following models:

- **User**: Authentication and user management
- **Chat**: Chat history and conversations
- **Attendance**: Student attendance tracking
- **Event**: School events and announcements
- **Marks**: Student grades and assessments
- **Notification**: System notifications

## Default Users

After setup, the following users are created:

| Role    | Username | Email                 | Password   |
| ------- | -------- | --------------------- | ---------- |
| Admin   | admin    | admin@smartedu.com    | admin123   |
| Student | student1 | student1@smartedu.com | student123 |
| Teacher | teacher1 | teacher1@smartedu.com | teacher123 |

## Configuration

The database configuration is in `config.py`:

- **Development**: SQLite database (`smartedu_ai.db`)
- **Production**: Environment variable `DATABASE_URL`
- **Testing**: In-memory SQLite database

## Environment Variables

Create a `.env` file in the backend directory:

```env
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here
DATABASE_URL=sqlite:///smartedu_ai.db
UPLOAD_FOLDER=uploads
```

## Troubleshooting

### Common Issues

1. **Import Errors**: Make sure you're in the backend directory
2. **Database Locked**: Close any other applications using the database
3. **Permission Errors**: Check file permissions in the instance directory

### Reset Database

To completely reset the database:

```bash
# Delete the database file
rm instance/smartedu_ai.db

# Run setup again
python setup_database.py
```

## Running the Application

After database setup, start the Flask application:

```bash
python run.py
```

The application will be available at `http://localhost:5000`

## Database Maintenance

### Backup

```bash
# Copy the database file
cp instance/smartedu_ai.db instance/smartedu_ai_backup.db
```

### Restore

```bash
# Restore from backup
cp instance/smartedu_ai_backup.db instance/smartedu_ai.db
```

## Support

If you encounter issues:

1. Check the error messages in the console
2. Verify all dependencies are installed
3. Ensure you have proper file permissions
4. Check that the database file is not locked by another process

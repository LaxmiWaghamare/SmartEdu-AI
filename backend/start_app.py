#!/usr/bin/env python3
"""
Start Flask Application
This script starts the Flask application and tests database connectivity
"""

import os
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

def start_app():
    """Start the Flask application"""
    print("🚀 Starting Flask application...")
    
    try:
        # Set environment variables
        os.environ['FLASK_ENV'] = 'development'
        os.environ['FLASK_DEBUG'] = '1'
        
        # Import and create app
        from app import create_app
        
        app = create_app()
        
        print("✅ Flask application created successfully!")
        print("🌐 Starting development server...")
        print("📱 Application will be available at: http://localhost:5000")
        print("🛑 Press Ctrl+C to stop the server")
        
        # Start the application
        app.run(host='0.0.0.0', port=5000, debug=True)
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 This might be due to missing dependencies or import issues")
        print("🔧 Try running: pip install -r requirements.txt")
        
    except Exception as e:
        print(f"❌ Error starting Flask app: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    start_app() 
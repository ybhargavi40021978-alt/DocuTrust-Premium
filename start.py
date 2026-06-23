#!/usr/bin/env python3
"""
Application launcher
"""
import os
import sys
import subprocess

def main():
    """Launch the application"""
    print("🚀 Starting DocuTrust-Premium...")
    
    # Check for required environment variables
    if not os.environ.get('OPENAI_API_KEY'):
        print("⚠️  WARNING: OPENAI_API_KEY is not set in environment variables.")
        print("Please set it in backend/.env file")
    
    # Install dependencies if needed
    if not os.path.exists('backend/venv'):
        print("📦 Installing Python dependencies...")
        subprocess.check_call([sys.executable, '-m', 'venv', 'backend/venv'])
        
        # Install requirements
        if sys.platform == 'win32':
            pip = 'backend/venv/Scripts/pip'
        else:
            pip = 'backend/venv/bin/pip'
        
        subprocess.check_call([pip, 'install', '-r', 'backend/requirements.txt'])
    
    # Start the server
    print("🌐 Starting server at http://localhost:5000")
    print("📱 Open frontend/index.html in your browser")
    
    # Set PYTHONPATH
    os.environ['PYTHONPATH'] = os.path.join(os.getcwd(), 'backend')
    
    # Run the Flask app
    if sys.platform == 'win32':
        python = 'backend/venv/Scripts/python'
    else:
        python = 'backend/venv/bin/python'
    
    subprocess.check_call([python, '-m', 'app.main'])

if __name__ == '__main__':
    main()
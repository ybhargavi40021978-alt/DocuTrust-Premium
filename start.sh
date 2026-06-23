#!/bin/bash

# DocuTrust-Premium Launcher

echo "🚀 Starting DocuTrust-Premium..."

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "backend/venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv backend/venv
fi

# Activate virtual environment
source backend/venv/bin/activate

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r backend/requirements.txt

# Check for OpenAI API key
if ! grep -q "OPENAI_API_KEY" backend/.env 2>/dev/null; then
    echo "⚠️  WARNING: OPENAI_API_KEY not set in backend/.env"
    echo "Please add your API key to the .env file"
fi

# Start the server
echo "🌐 Starting server..."
cd backend
python -m app.main
@echo off
echo 🚀 Starting DocuTrust-Premium...

:: Check for Python
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Python is required but not installed.
    exit /b 1
)

:: Create virtual environment if it doesn't exist
if not exist "backend\venv" (
    echo 📦 Creating virtual environment...
    python -m venv backend\venv
)

:: Activate virtual environment
call backend\venv\Scripts\activate.bat

:: Install dependencies
echo 📦 Installing dependencies...
pip install -r backend\requirements.txt

:: Check for OpenAI API key
findstr "OPENAI_API_KEY" backend\.env >nul
if %errorlevel% neq 0 (
    echo ⚠️  WARNING: OPENAI_API_KEY not set in backend\.env
    echo Please add your API key to the .env file
)

:: Start the server
echo 🌐 Starting server...
cd backend
python -m app.main
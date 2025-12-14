@echo off
REM Tech Anxiety Dashboard - Windows Local Development Run Script

echo 🚀 Starting Tech Anxiety Dashboard (Local Development)...

REM Check Python version
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo ⬆️  Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo ⚙️  Creating .env file from template...
    copy .env.template .env
    echo 📝 Please edit .env file with your API keys before running again.
    echo    You can run the app without API keys - it will use sample data.
)

REM Create necessary directories
echo 📁 Creating directories...
if not exist "logs" mkdir logs
if not exist "data\cache" mkdir data\cache
if not exist "data\sample" mkdir data\sample
if not exist "exports" mkdir exports

REM Set environment variables
set PYTHONPATH=%cd%

REM Run the application
echo 🌐 Starting Streamlit application...
echo 📊 Access the dashboard at: http://localhost:8501
streamlit run main.py --server.port 8501 --server.address 0.0.0.0

pause
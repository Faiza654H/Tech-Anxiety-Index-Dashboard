@echo off
REM Tech Anxiety Dashboard - Windows Deployment Script

echo 🚀 Tech Anxiety Dashboard Deployment Script
echo ============================================

REM Check if Docker is installed
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker is not installed. Please install Docker Desktop first.
    pause
    exit /b 1
)

REM Check if Docker Compose is available
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker Compose is not available. Please ensure Docker Desktop is running.
    pause
    exit /b 1
)

echo ✅ Prerequisites satisfied

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo ⚙️  Creating .env file from template...
    copy .env.template .env
    echo 📝 Please edit .env file with your API keys.
    echo    The application will use sample data if API keys are not provided.
)

REM Create necessary directories
echo 📁 Creating directories...
if not exist "data\cache" mkdir data\cache
if not exist "data\sample" mkdir data\sample
if not exist "logs" mkdir logs
if not exist "exports" mkdir exports

REM Build and start the application
echo 🔨 Building Docker image...
docker-compose build

echo 🚀 Starting application...
docker-compose up -d

REM Wait for application to start
echo ⏳ Waiting for application to start...
timeout /t 10 /nobreak >nul

REM Check if application is running
docker-compose ps | findstr "Up" >nul
if errorlevel 1 (
    echo ❌ Application failed to start. Check logs with: docker-compose logs
    pause
    exit /b 1
) else (
    echo ✅ Application is running successfully!
    echo 🌐 Access the dashboard at: http://localhost:8501
    echo.
    echo 📊 To view logs: docker-compose logs -f
    echo 🛑 To stop: docker-compose down
    echo 🔄 To restart: docker-compose restart
)

pause
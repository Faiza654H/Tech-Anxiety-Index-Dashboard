#!/bin/bash

# Tech Anxiety Dashboard - Local Development Run Script
# This script sets up the environment and runs the Streamlit application locally

set -e

echo "🚀 Starting Tech Anxiety Dashboard (Local Development)..."

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}' | cut -d. -f1,2)
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Python 3.8+ is required. Current version: $python_version"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "⚙️  Creating .env file from template..."
    cp .env.template .env
    echo "📝 Please edit .env file with your API keys before running again."
    echo "   You can run the app without API keys - it will use sample data."
fi

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p logs data/cache data/sample exports

# Set environment variables
export PYTHONPATH="$(pwd)"

# Run the application
echo "🌐 Starting Streamlit application..."
echo "📊 Access the dashboard at: http://localhost:8501"
streamlit run main.py --server.port 8501 --server.address 0.0.0.0
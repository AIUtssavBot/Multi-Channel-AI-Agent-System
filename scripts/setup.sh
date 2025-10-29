# scripts/setup.sh - Initial Setup Script

#!/bin/bash

echo "🚀 Setting up JARVIS AI System..."

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.11+"
    exit 1
fi

# Check Node
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18+"
    exit 1
fi

echo "✅ Prerequisites check passed"

# Backend setup
echo "📦 Setting up backend..."
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Create .env if not exists
if [ ! -f .env ]; then
    cp .env.example .env
    echo "⚠️  Please edit backend/.env and add your API keys"
fi

cd ..

# Frontend setup
echo "📦 Setting up frontend..."
cd frontend
npm install

# Create .env if not exists
if [ ! -f .env ]; then
    echo "REACT_APP_API_URL=http://localhost:8000" > .env
fi

cd ..

echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit backend/.env and add your API keys"
echo "2. Start backend: cd backend && source venv/bin/activate && uvicorn app.main:app --reload"
echo "3. Start frontend: cd frontend && npm start"
echo ""
echo "Or use Docker: docker-compose up"

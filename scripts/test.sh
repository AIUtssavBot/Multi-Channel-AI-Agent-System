# scripts/test.sh - Run Tests

#!/bin/bash

echo "🧪 Running tests..."

# Backend tests
echo "Testing backend..."
cd backend
source venv/bin/activate
pytest tests/ -v
cd ..

# Frontend tests
echo "Testing frontend..."
cd frontend
npm test -- --watchAll=false
cd ..

echo "✅ Tests complete!"
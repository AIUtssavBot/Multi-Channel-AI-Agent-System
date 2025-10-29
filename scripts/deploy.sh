# scripts/deploy.sh - Deployment Script

#!/bin/bash

echo "🚀 Deploying JARVIS AI System..."

# Build backend
echo "Building backend..."
cd backend
docker build -t jarvis-backend:latest .
cd ..

# Build frontend
echo "Building frontend..."
cd frontend
npm run build
docker build -t jarvis-frontend:latest .
cd ..

# Deploy with docker-compose
echo "Deploying with Docker Compose..."
docker-compose up -d

echo "✅ Deployment complete!"
echo "Access the application at http://localhost:3000"
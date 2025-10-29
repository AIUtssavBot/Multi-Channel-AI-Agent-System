# ============================================================================
# frontend/Dockerfile - Frontend Docker Image
# ============================================================================

FROM node:18-alpine AS build

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci --quiet

# Copy application code
COPY . .

# Build production assets
# Note: REACT_APP_* variables must be provided at build-time
RUN npm run build

# Lightweight runtime using "serve" (no Nginx)
FROM node:18-alpine AS runtime
WORKDIR /app

RUN npm i -g serve@14

# Copy build output
COPY --from=build /app/build ./build

EXPOSE 3000

CMD ["serve", "-s", "build", "-l", "3000"]

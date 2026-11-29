# Stage 1: Build React application
FROM node:22 AS client-build

WORKDIR /app/client

COPY client/package*.json ./

RUN npm ci

COPY client/ ./

RUN npm run build


# Stage 2: Setup Flask application
FROM python:3.12-slim

WORKDIR /app

# Copy server code
COPY server/ ./server/

# Copy React production build
COPY --from=client-build /app/client/build ./client/build

# Install Python dependencies
RUN pip install --no-cache-dir -r server/requirements.txt

# Move into server directory
WORKDIR /app/server

# Start Flask using Gunicorn
CMD ["sh", "-c", "gunicorn app:app --bind 0.0.0.0:${PORT:-10000}"]
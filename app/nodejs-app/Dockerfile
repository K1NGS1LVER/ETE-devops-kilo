# Production-style Dockerfile for Cats vs Dogs Node.js application
# Multi-stage build for smaller production image

# Stage 1: Build stage
FROM node:20-alpine AS builder

# Set working directory
WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production && npm cache clean --force

# Stage 2: Production stage
FROM node:20-alpine AS production

# Metadata
LABEL org.opencontainers.image.title="cats-vs-dogs-nodejs" \
      org.opencontainers.image.description="Cats vs Dogs voting application - Node.js version" \
      org.opencontainers.image.version="1.0.0" \
      org.opencontainers.image.authors="DevOps Team"

# Sensible Node.js defaults for containers
ENV NODE_ENV=production \
    NODE_OPTIONS="--max-old-space-size=512" \
    PORT=3000

# Create non-root user
RUN addgroup -S appgroup && adduser -S -G appgroup -u 10001 appuser

WORKDIR /app

# Copy built dependencies from builder stage
COPY --from=builder /app/node_modules ./node_modules

# Copy application code
COPY --chown=appuser:appgroup app.js ./
COPY --chown=appuser:appgroup public ./public
COPY --chown=appuser:appgroup package*.json ./

# Switch to non-root user
USER 10001

# Document the port (EXPOSE does not publish it; -p does)
EXPOSE 3000

# Health check
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
  CMD wget -qO- http://127.0.0.1:${PORT}/healthz || exit 1

# Exec form so the app is PID 1 and receives SIGTERM directly
CMD ["node", "app.js"]
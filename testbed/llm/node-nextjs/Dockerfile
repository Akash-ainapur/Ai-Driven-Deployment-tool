# Stage 1: Dependency Installation
FROM node:20-slim AS deps
WORKDIR /app

# Install dependencies for Next.js, including dev dependencies for building
COPY package.json package-lock.json* ./
RUN npm ci

# Stage 2: Builder
FROM node:20-slim AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .

# Build the Next.js application
ENV NEXT_TELEMETRY_DISABLED 1
RUN npm run build

# Stage 3: Runner
FROM node:20-slim AS runner
WORKDIR /app

# Ensure correct user and group ownership for security
RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nextjs

# Copy essential files from the builder stage
COPY --from=builder /app/public ./public
COPY --from=builder /app/.next ./.next
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/package.json ./package.json

# Expose the port Next.js uses
EXPOSE 3000

# Set the user to a non-root user
USER nextjs

# Set environment variables for Next.js production
ENV NODE_ENV production
ENV PORT 3000

# Start the Next.js application
CMD ["npm", "start"]

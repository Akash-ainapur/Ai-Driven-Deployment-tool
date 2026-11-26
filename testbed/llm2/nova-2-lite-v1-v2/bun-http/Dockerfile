# Use the official Bun image for a Node.js environment
FROM oven/bun:latest

# Set the working directory in the container
WORKDIR /app

# Copy only the necessary files from the build context
COPY index.ts package.json ./

# Expose the port the application listens on
EXPOSE 3000

# Command to run the application
CMD ["bun", "run", "index.ts"]

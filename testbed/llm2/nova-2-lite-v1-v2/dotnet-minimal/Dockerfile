# Use the official .NET 8 runtime image as the base
FROM mcr.microsoft.com/dotnet/aspnet:8.0

# Set the working directory for the app
WORKDIR /app

# Copy the project file and restore dependencies
COPY app.csproj .
RUN dotnet restore

# Copy the rest of the application files
COPY . .

# Expose the port the app listens on (8080)
EXPOSE 8080

# Set the PORT environment variable to match the exposed port
ENV PORT=8080

# Run the application
CMD ["dotnet", "app.dll"]

# Stage 1: Build the .NET application
FROM mcr.microsoft.com/dotnet/sdk:8.0-alpine AS build

WORKDIR /app

# Copy the csproj file and restore dependencies
COPY *.csproj ./
RUN dotnet restore

# Copy the remaining source code
COPY . .

# Publish the application
RUN dotnet publish -c Release -o out

# Stage 2: Create the final runtime image
FROM mcr.microsoft.com/dotnet/aspnet:8.0-alpine AS runtime

WORKDIR /app

# Copy the published output from the build stage
COPY --from=build /app/out ./

# Expose the port your application listens on (default for ASP.NET Core)
EXPOSE 8080

# Define the entrypoint to run the application
ENTRYPOINT ["dotnet", "app.dll"]

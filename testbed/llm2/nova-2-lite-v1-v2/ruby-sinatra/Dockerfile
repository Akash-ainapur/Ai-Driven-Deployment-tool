# Use the official Ruby image as the base
FROM ruby:3.2

# Set working directory in the container
WORKDIR /app

# Copy Gemfile and Gemfile.lock into the container
COPY Gemfile Gemfile.lock ./

# Install dependencies
RUN bundle config set --local path 'vendor/bundle' && \
    bundle install

# Copy the rest of the application code
COPY . .

# Expose the port the app runs on (assuming it's 4567 as per Sinatra default)
EXPOSE 4567

# Command to run the application
CMD ["puma", "-b", "tcp://0.0.0.0:4567"]

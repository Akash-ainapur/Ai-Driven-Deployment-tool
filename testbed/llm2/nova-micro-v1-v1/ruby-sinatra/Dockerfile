FROM ruby:3.2-alpine
WORKDIR /app
COPY Gemfile Gemfile.lock./
RUN bundle install
COPY ..
CMD ["ruby", "app.rb"]

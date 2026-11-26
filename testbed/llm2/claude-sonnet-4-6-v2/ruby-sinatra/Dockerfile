FROM ruby:3.2-slim

WORKDIR /app

COPY Gemfile .
RUN bundle install

COPY app.rb .
COPY config.ru .

EXPOSE 4567

CMD ["bundle", "exec", "rackup", "--host", "0.0.0.0", "--port", "4567", "config.ru"]

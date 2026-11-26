FROM ruby:3.2-slim

WORKDIR /app

COPY Gemfile Gemfile.lock* ./

RUN bundle install --deployment --without development test

COPY app.rb config.ru ./

ENV PORT=4567

EXPOSE 4567

CMD ["rackup", "--host", "0.0.0.0", "--port", "4567"]

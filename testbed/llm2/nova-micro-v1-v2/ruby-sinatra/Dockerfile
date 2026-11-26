FROM ruby:2.7

WORKDIR /app

COPY Gemfile Gemfile
RUN bundle install

COPY config.ru /app/config.ru
COPY app.rb /app/app.rb

EXPOSE 4567

ENV PORT 4567

CMD ["rackup", "config.ru", "-p", "$PORT", "-o", "0.0.0.0"]

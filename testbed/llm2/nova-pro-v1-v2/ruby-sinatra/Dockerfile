FROM ruby:3.0 AS builder

WORKDIR /app

COPY Gemfile Gemfile.lock./
RUN bundle install

COPY ..

CMD ["bundle", "exec", "rackup", "-p", "9292", "-o", "0.0.0.0", "-s", "puma"]

EXPOSE 9292
ENV PORT 9292

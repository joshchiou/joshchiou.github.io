# Local preview container: `docker compose up`, then http://localhost:8080.
# Ruby 3.3 and the gems in Gemfile.lock, as in CI (which gets Ruby 3.3 from pixi.lock).
FROM ruby:3.3-bookworm

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update -y && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    imagemagick \
    inotify-tools \
    locales \
    procps \
    zlib1g-dev && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

RUN sed -i '/en_US.UTF-8/s/^# //g' /etc/locale.gen && locale-gen

# bibtex-ruby fails on the bib's non-ASCII names under a US-ASCII locale.
ENV LANG=en_US.UTF-8 \
    LANGUAGE=en_US:en \
    LC_ALL=en_US.UTF-8 \
    JEKYLL_ENV=production

WORKDIR /srv/jekyll

COPY Gemfile Gemfile.lock /srv/jekyll/
RUN gem install bundler -v "$(tail -n 1 Gemfile.lock | tr -d ' ')" && bundle install --no-cache

EXPOSE 8080

COPY bin/entry_point.sh /tmp/entry_point.sh

CMD ["/tmp/entry_point.sh"]

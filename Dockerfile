FROM debian:bookworm-slim
WORKDIR /app
ENV DEBIAN_FRONTEND=noninteractive
ENV PATH="/usr/games:${PATH}"
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        bash \
        fortune-mod \
	fortunes-min \
        cowsay \
        netcat-openbsd && \
    rm -rf /var/lib/apt/lists/*
RUN useradd --system --no-create-home --shell /usr/sbin/nologin wisecow
COPY wisecow.sh ./wisecow.sh
RUN chmod 755 /app/wisecow.sh && \
    chown -R wisecow:wisecow /app
USER wisecow
EXPOSE 4499
CMD ["bash", "./wisecow.sh"]


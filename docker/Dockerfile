FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        bash \
        coreutils \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /tmp/linux-learn-workspace

WORKDIR /tmp/linux-learn-workspace

CMD ["bash", "-l"]

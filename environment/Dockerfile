FROM python:3.12.16-slim-bookworm@sha256:8d9018c7661408c90e94dc7e6b8aae480d88d3d06b9986459a8bdb0da3b21b05

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log

# Pinned multi-platform Docker Official Python image; update digest deliberately.
FROM python:3.14-slim@sha256:f57c4c23b985d95deea5bc5249e2f9c8a512b4cc9d5d3fd31900cbd2f5f0a604

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

WORKDIR /app

COPY src/pilot/ ./src/pilot/
COPY examples/knowledge_base.json ./examples/knowledge_base.json
COPY examples/tickets/ ./examples/tickets/
COPY tests/ ./tests/

USER 10001:10001

CMD ["python", "-m", "pilot", "--ticket", "examples/tickets/delivery.json"]


FROM python:3.13-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

RUN useradd --create-home appuser

COPY --chown=appuser:appuser . .

RUN mkdir -p /data && \
    chown -R appuser:appuser /app /data

USER appuser

ENTRYPOINT ["/bin/sh", "/app/docker-entrypoint.sh"]

CMD ["python", "main.py"]

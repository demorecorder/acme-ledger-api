FROM dhi.io/python:3.12-alpine3.23-dev AS builder

WORKDIR /build
COPY requirements.txt .
RUN python -m venv /build/venv \
    && /build/venv/bin/pip install --no-cache-dir -r requirements.txt \
    && /build/venv/bin/pip uninstall -y pip


FROM dhi.io/python:3.12-alpine3.23 AS runner

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH"

COPY --from=builder --chown=65532:65532 /build/venv /opt/venv
COPY --chown=65532:65532 app/ ./app/

EXPOSE 8000


HEALTHCHECK --interval=15s --timeout=3s --start-period=5s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health')"]

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
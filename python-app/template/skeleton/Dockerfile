FROM python:${{ values.pythonVersion }}-slim AS base

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

USER nobody
CMD ["gunicorn", "--bind", "0.0.0.0:${{ values.port }}", "--workers", "2", "src.app:app"]

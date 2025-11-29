FROM python:3.11-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
COPY services/api/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY services/api/ ./
ENV PATH="/root/.local/bin:$PATH"
CMD ["gunicorn", "amrutam.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]

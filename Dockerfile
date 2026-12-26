FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY application.py messages.py ./

ARG APP_VERSION=1.0
ENV APP_VERSION=${APP_VERSION}
ENV PORT=5000
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

EXPOSE 5000

RUN useradd --create-home --uid 10001 appuser
USER appuser

CMD ["python", "application.py"]

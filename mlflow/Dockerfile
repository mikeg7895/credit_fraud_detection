FROM python:3.11-slim

WORKDIR /mlflow

# Instalar MLflow y gunicorn
RUN pip install --no-cache-dir mlflow==3.6.0 gunicorn

RUN mkdir -p /mlflow/artifacts /mlflow/backend && \
    chmod -R 777 /mlflow

ENV PYTHONUNBUFFERED=1
ENV MLFLOW_TRACKING_INSECURE_TLS=true

EXPOSE 5000

ENTRYPOINT ["mlflow", "server"]

FROM python:3.11-slim

WORKDIR /model_service

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . . 

ENV PYTHONPATH=/model_service/src

ENV PYTHONUNBUFFERED=1

CMD ["python", "/model_service/src/main.py"]


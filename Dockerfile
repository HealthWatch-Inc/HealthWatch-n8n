FROM python:3.14-alpine

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY mock .

ENV MQTT_BROKER=mosquitto
ENV MQTT_PORT=1883

ENTRYPOINT ["python", "all_data_sender.py"]
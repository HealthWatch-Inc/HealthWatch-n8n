# HealthWatch - n8n

HealthWatch es una plataforma integral de monitoreo remoto orientada a la salud geriátrica (IoMT), diseñada para la detección automatizada de caídas y anomalías cardíacas en adultos mayores. Este repositorio centraliza la orquestación del sistema mediante n8n, integrando flujos inteligentes, ingesta de datos en tiempo real y microservicios de Inteligencia Artificial.

## Arquitectura del Sistema

El ecosistema opera bajo una [arquitectura](./docs/architecture.puml) modular basada en cuatro capas:

1. Capa de Percepción: Dispositivos ESP32 o scripts de simulación que transmiten telemetría biométrica (sensores MPU6050 y MAX30100).

2. Capa de Red e Ingesta: Broker MQTT (Mosquitto) para transporte ligero y Telegraf para la persistencia masiva y directa hacia InfluxDB 3.

3. Capa de Procesamiento, Almacenamiento y Orquestación: n8n como motor de flujos basado en eventos, influxdb como base de datos de series temporales y FastAPI como servicio REST para gestión de datos y exposición de modelos.

4. Capa de Aplicación: Paneles en Grafana para monitorización global y aplicación móvil orientado a cuidadores.

## Repositorios del Ecosistema

- **[IoT Firmware](https://github.com/HealthWatch-Inc/HealthWatch-IoT)**: Lógica de control para el ESP32 (PlatformIO).
- **[Modelos ML](https://github.com/HealthWatch-Inc/HealthWatch-ML)**: Modelos predictivos para detección de anomalías.
- **[Backend API](https://github.com/HealthWatch-Inc/HealthWatch-Backend)**: API en FastAPI para la gestión de datos, usuarios, Firebase y exposición de modelos.
- **[App Movil](https://github.com/HealthWatch-Inc/HealthWatch-App)**: Cliente móvil (React Native) para recepción de alertas críticas y monitoreo
- **[N8N](https://github.com/HealthWatch-Inc/HealthWatch-n8n)**: Integración de n8n para generar alertas de anomalías.

## Guía de Despliegue Local

> [!CAUTION]
> Por limitaciones técnicas, los servicios de backend y movil no se encuentran en los servicios del docker-compose. Para correr dichos servicios, siga los pasos detalladaos en sus respectivos repositorios.

1. Clona el repositorio y configura las variables de entorno basadas en el ejemplo:

```bash
cp .env.example .env
```

2. Levanta los servicios de docker

```bash
docker compose up -d
```

3. Genera un token administrativo para InfluxDB3

```bash
docker exec -it influxdb3-core influxdb3 create token --admin
```

4. Copia el token generado al .env y reinicia los servicios

```bash
docker compose up -d
```

5. Verifica el funcionamiento observando los logs del simulador

```bash
docker logs -f mock
```

## Modelo de datos

Los datos enviados por el ESP32 o scripts de simulación se envian al topico `healthwatch/{id_patient}/{id_device}/biometrics` en formato JSON. Telegraf intercepta estos mensajes para almacenarlos en InfluxDB 3:

```yml
table: biometrics
tags:
  id_patient: id_patient
  id_device: id_device
fields:
  # m/s^2
  ax: acceleration_x (float)
  ay: acceleration_y (float)
  az: acceleration_z (float)
  # rad/s
  gx: gyro_x (float)
  gy: gyro_y (float)
  gz: gyro_z (float)
  # °C
  temp: temp (float)
  # BPM
  heart_rate: heart_rate (float)
  # %
  spo2: spo2 (int)
  # dBm
  rssi: wi-fi signal (int)
  # %
  battery: battery_level (int)
```

## Interfaces y Servicios GUI

Una vez levantado el entorno mediante Docker Compose, puedes acceder a las herramientas de control y visualización:

- **n8n**: Orquestados de flujos [localhost:5678](http://localhost:5678)
- **Grafana**: Dashboard Administrativo [localhost:3000](http://localhost:3000)

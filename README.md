# HealthWatch - n8n

## Guía de Despliegue

1. Configura el archivo de entorno basado en el ejemplo

```bash
cp .env.example .env
```

2. Levanta los servicios de docker

```bash
docker compose up -d
```

3. Genera un token para InfluxDB3

```bash
docker exec -it influxdb3-core influxdb3 create token --admin
```

4. Copia el token generado y reinicia los servicios

```bash
docker compose up -d
```

## Tópicos

1. `healthwatch/+/+/biometrics`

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

2. `healthwatch/patient/+/sensor/mpu6050`

3. `healthwatch/patient/+/sensor/max30100`

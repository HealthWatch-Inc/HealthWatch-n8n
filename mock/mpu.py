import sys
import time
import json
import random
import math
import paho.mqtt.client as mqtt

ID_PATIENT = sys.argv[1] if len(sys.argv) == 2 else "adulto_mayor_test"

# Configuración
BROKER = "localhost"
PORT = 1883
TOPIC = f"healthwatch/patient/{ID_PATIENT}/sensor/mpu6050"

client = mqtt.Client()

print("Conectando MPU6050 (Acelerómetro/Giroscopio)...")
client.connect(BROKER, PORT, 60)
print(f"¡Conectado! Publicando en: {TOPIC}")

tick = 0
while True:
    tick += 1
    
    # Simulación de Movimiento Fisiológico
    ax = 0.1 * math.sin(tick * 0.5) + random.uniform(-0.05, 0.05)
    ay = 0.2 * math.cos(tick * 0.3) + random.uniform(-0.05, 0.05)
    az = 9.81 + random.uniform(-0.1, 0.1)
    
    gx = 0.02 * math.sin(tick * 0.2)
    gy = 0.01 * math.cos(tick * 0.4)
    gz = random.uniform(-0.01, 0.01)

    # Simulación de caída fuerte cada 120 segundos
    if tick % 120 == 0:
        print("⚠️ [MOCK MPU] ¡Simulando evento de caída detectada!")
        ax, ay, az = random.uniform(25.0, 35.0), random.uniform(20.0, 30.0), random.uniform(-5.0, 5.0)
        gx, gy, gz = random.uniform(5.0, 10.0), random.uniform(5.0, 10.0), random.uniform(5.0, 10.0)

    payload = {
        "paciente_id": ID_PATIENT,
        "sensor": "mpu6050",
        "ax": round(ax, 3),
        "ay": round(ay, 3),
        "az": round(az, 3),
        "gx": round(gx, 4),
        "gy": round(gy, 4),
        "gz": round(gz, 4)
    }

    client.publish(TOPIC, json.dumps(payload))
    print(f"[MPU6050] Enviando datos de movimiento...")
    time.sleep(1.0)
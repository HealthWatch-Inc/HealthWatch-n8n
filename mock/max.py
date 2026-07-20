import sys
import time
import json
import random
import paho.mqtt.client as mqtt

ID_PATIENT = sys.argv[1] if len(sys.argv) == 2 else "adulto_mayor_test"

# Configuración
BROKER = "localhost"
PORT = 1883
TOPIC = f"healthwatch/patient/{ID_PATIENT}/sensor/max30100"

client = mqtt.Client()

print("Conectando MAX30100 (Signos Vitales)...")
client.connect(BROKER, PORT, 60)
print(f"¡Conectado! Publicando en: {TOPIC}")

heart_rate = 72.0
spo2 = 98
tick = 0

while True:
    tick += 1
    
    # Simulación de Signos Vitales normales
    heart_rate += random.uniform(-1.5, 1.5)
    heart_rate = max(60.0, min(heart_rate, 95.0))
    
    spo2 = random.randint(95, 97) if random.random() > 0.95 else random.randint(97, 99)
        
    # Taquicardia y baja de oxígeno simulada cada 120 segundos
    if tick % 120 == 0:
        print("🚨 [MOCK MAX] ¡Simulando anomalía cardíaca severa!")
        heart_rate = random.uniform(115.0, 135.0) 
        spo2 = random.randint(90, 94)

    payload = {
        "paciente_id": ID_PATIENT,
        "sensor": "max30100",
        "heart_rate": round(heart_rate, 1),
        "spo2": int(spo2),
        "temp": round(36.4 + random.uniform(-0.3, 0.3), 1)
    }

    client.publish(TOPIC, json.dumps(payload))
    print(f"[MAX30100] Enviando pulso y SpO2...")
    time.sleep(1.0)
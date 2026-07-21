import os
import sys
import time
import json
import random
import math
from dotenv import load_dotenv
import paho.mqtt.client as mqtt

load_dotenv()

if len(sys.argv) == 3:
    ID_PATIENT = sys.argv[1]
    ID_DEVICE = sys.argv[2]
else:
    ID_PATIENT = "paciente_autorizado_1"
    ID_DEVICE = "dispositivo_reloj_01"

# Configuración
BROKER = os.getenv("MQTT_BROKER") or "localhost"
PORT = int(os.getenv("MQTT_PORT") or 1883)
TOPIC = f"healthwatch/{ID_PATIENT}/{ID_DEVICE}/biometrics"

client = mqtt.Client(client_id=f"mock_sender_{ID_PATIENT}_{ID_DEVICE}")

print("Esperando a que el broker MQTT esté listo...")
while True:
    try:
        client.connect(BROKER, PORT, 60)
        break
    except Exception as e:
        print(f"Broker no disponible: {e}")
        time.sleep(2)

print("¡Conectado al Broker MQTT! Iniciando envío de datos simulados...")

heart_rate = 72.0
spo2 = 98
battery = 100
tick = 0

while True:
    tick += 1
    
    # 1. Simulación base de Signos Vitales
    heart_rate += random.uniform(-1.5, 1.5)
    heart_rate = max(60.0, min(heart_rate, 95.0))
    
    if random.random() > 0.95:
        spo2 = random.randint(95, 97)
    else:
        spo2 = random.randint(97, 99)
        
    # 2. Simulación de Red y Batería
    rssi = random.randint(-65, -45)
    if tick % 120 == 0 and battery > 1:
        battery -= 1

    # 3. Simulación de Movimiento base
    ax = 0.1 * math.sin(tick * 0.5) + random.uniform(-0.05, 0.05)
    ay = 0.2 * math.cos(tick * 0.3) + random.uniform(-0.05, 0.05)
    az = 9.81 + random.uniform(-0.1, 0.1)
    
    gx = 0.02 * math.sin(tick * 0.2)
    gy = 0.01 * math.cos(tick * 0.4)
    gz = random.uniform(-0.01, 0.01)

    # -------------------------------------------------------------
    # BANDERAS DE DETECCIÓN INDEPENDIENTES
    # -------------------------------------------------------------
    is_fall = False
    is_cardiac_anomaly = False
    alerts = []

    # A) SIMULACIÓN DE CAÍDA FÍSICA (Cada 120 segundos)
    if tick % 120 == 0:
        print("⚠️ [MOCK] Impacto fuerte/caída detectada...")
        ax, ay, az = random.uniform(25.0, 35.0), random.uniform(20.0, 30.0), random.uniform(-5.0, 5.0)
        gx, gy, gz = random.uniform(5.0, 10.0), random.uniform(5.0, 10.0), random.uniform(5.0, 10.0)
        is_fall = True
        alerts.append("HARD_IMPACT_DETECTED")

    # B) SIMULACIÓN DE ANOMALÍA CARDÍACA / SIGNOS (Cada 75 segundos)
    if tick % 75 == 0:
        print("🚨 [MOCK] Anomalía cardíaca/fisiológica detectada...")
        heart_rate = random.uniform(140.0, 165.0)  # Taquicardia severa / Arritmia
        spo2 = random.randint(90, 94)               # Desaturación
        is_cardiac_anomaly = True
        alerts.append("TACHYCARDIA_WARNING")
        alerts.append("LOW_SPO2")

    # -------------------------------------------------------------
    # RESOLUCIÓN DEL TIPO DE EVENTO Y SEVERIDAD
    # -------------------------------------------------------------
    if is_fall and is_cardiac_anomaly:
        # Caída + Anomalía Cardíaca juntas = EMERGENCIA CRÍTICA
        event_type = "EMERGENCY"
        severity = "CRITICAL"
        alerts.append("SYNCOPE_OR_CARDIAC_FALL")

    elif is_fall:
        # Solo Caída física (ej. tropezón simple)
        event_type = "FALL_DETECTED"
        severity = "HIGH"

    elif is_cardiac_anomaly:
        # Solo anomalía en signos vitales (ej. arritmia en reposo)
        event_type = "VITAL_ANOMALY"  # O "SIGNOS_ALERT"
        severity = "HIGH"

    else:
        # Estado normal sin alertas
        event_type = "NORMAL"
        severity = "INFO"

    # -------------------------------------------------------------
    # PAYLOAD ESTRUCTURADO
    # -------------------------------------------------------------
    payload = {
        "id_patient": ID_PATIENT,
        "id_device": ID_DEVICE,
        "timestamp": int(time.time()),
        "event_type": event_type,     # "NORMAL", "FALL_DETECTED", "VITAL_ANOMALY", "EMERGENCY"
        "severity": severity,         # "INFO", "HIGH", "CRITICAL"
        "alerts": alerts,             # Detalles de las anomalías presentes
        "ax": round(ax, 3),
        "ay": round(ay, 3),
        "az": round(az, 3),
        "gx": round(gx, 4),
        "gy": round(gy, 4),
        "gz": round(gz, 4),
        "temp": round(36.4 + random.uniform(-0.3, 0.3), 1),
        "heart_rate": round(heart_rate, 1),
        "spo2": int(spo2),
        "rssi": int(rssi),
        "battery": int(battery)
    }

    client.publish(TOPIC, json.dumps(payload))
    print(f"[MOCK] Enviando -> Evento: {event_type} | Severidad: {severity} | Alertas: {alerts}")
    time.sleep(1.0)
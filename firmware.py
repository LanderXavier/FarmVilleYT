import serial
import json
import requests
import time

# ================= CONFIG =================
SERIAL_PORT = "/dev/ttyACM0"
BAUDRATE = 9600

BASE_URL = "http://192.168.3.115:8000"

URL_HIST = f"{BASE_URL}/historial"
URL_RT   = f"{BASE_URL}/rt/1"

# ==========================================

def conectar_serial():
    while True:
        try:
            ser = serial.Serial(SERIAL_PORT, BAUDRATE, timeout=1)
            print("✅ Conectado al Arduino")
            time.sleep(2)
            return ser
        except Exception as e:
            print("❌ Error conectando serial:", e)
            time.sleep(3)

ser = conectar_serial()

print("🚀 Escuchando Arduino...")

while True:
    try:
        line = ser.readline().decode(errors="ignore").strip()

        if not line or "ERROR" in line:
            continue

        print("📥 Recibido:", line)

        # Parse JSON del Arduino
        data = json.loads(line)

        temp = data.get("temp", 0)
        hum  = data.get("hum", 0)
        suelo = data.get("suelo", 0)

        # ================= HISTORIAL =================
        payload_hist = {
            "id_sector": 1,
            "temperatura": temp,
            "humedad_aire": hum,
            "humedad_suelo": suelo,
            "luz": 0
        }

        try:
            r1 = requests.post(URL_HIST, json=payload_hist, timeout=3)
            print("📤 Historial:", r1.status_code)
        except Exception as e:
            print("❌ Error enviando historial:", e)

        # ================= RT =================
        payload_rt = {
            "temp_actual": temp,
            "hum_aire_actual": hum,
            "hum_suelo_actual": suelo,
            "luz_actual": 0
        }

        try:
            r2 = requests.post(URL_RT, json=payload_rt, timeout=3)
            print("⚡ RT:", r2.status_code)
        except Exception as e:
            print("❌ Error enviando RT:", e)

        print("-----")

        time.sleep(2)

    except json.JSONDecodeError:
        print("⚠️ JSON inválido:", line)

    except Exception as e:
        print("💥 Error general:", e)
        time.sleep(2)
import time
import json
import requests
from datetime import datetime

# SIMULASI UID RFID (ganti dengan pyscard jika hardware siap)
def read_rfid_uid():
    return "04AABBCCDD112233"

NEXTJS_API_URL = "http://localhost:3001/api/scan"

BACKUP_FILE = f"backup_data/rfid_backup_{datetime.now().strftime('%Y%m%d')}.json"

def backup_offline(data):
    try:
        with open(BACKUP_FILE, "a") as f:
            f.write(json.dumps(data) + "\n")
    except Exception as e:
        print("Backup gagal:", e)

while True:
    uid = read_rfid_uid()
    payload = {
        "uid": uid,
        "timestamp": datetime.now().isoformat()
    }

    try:
        res = requests.post(NEXTJS_API_URL, json=payload, timeout=5)
        print("Sent:", res.json())
    except Exception as e:
        print("Gagal kirim, backup offline")
        backup_offline(payload)

    time.sleep(3)

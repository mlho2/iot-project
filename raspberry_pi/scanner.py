from bluepy.btle import Scanner
from utils import rssi_to_distance, log_beacon, get_local_ip
from mqtt_publish import publish_beacon
from dotenv import load_dotenv
import os
import time

load_dotenv()

TARGET_MAC = os.getenv("BEACON_MAC")
TARGET_UUID = os.getenv("BEACON_UUID").replace("-", "")
BEACON_MAJOR = int(os.getenv("BEACON_MAJOR"))
BEACON_MINOR = int(os.getenv("BEACON_MINOR"))
TX_POWER = int(os.getenv("TX_POWER"))
SOURCE_IP = get_local_ip()

scanner = Scanner()
print("Raspberry Pi BLE Scanner started...")

while True:
    devices = scanner.scan(2.0)
    for dev in devices:
        # Match by MAC address
        if dev.addr.upper() == TARGET_MAC.upper():
            rssi = dev.rssi
            distance = rssi_to_distance(rssi, TX_POWER)
            
            # Log locally
            log_beacon(TARGET_MAC, SOURCE_IP, rssi, distance)
            
            # Publish to MQTT
            publish_beacon(TARGET_MAC, SOURCE_IP, rssi, distance)
    
    time.sleep(1)

import math
import logging
import os
import socket

if not os.path.exists("logs"):
    os.makedirs("logs")

logging.basicConfig(
    filename="logs/scanner.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "unknown"
    finally:
        s.close()
    return ip

def rssi_to_distance(rssi, tx_power=-59):
    if rssi == 0:
        return -1
    ratio = rssi / tx_power
    if ratio < 1.0:
        return math.pow(ratio, 10)
    else:
        distance = 0.89976 * math.pow(ratio, 7.7095) + 0.111
        return distance

def log_beacon(beacon_mac, source_ip, rssi, distance):
    msg = f"Beacon {beacon_mac} | Source IP: {source_ip} | RSSI: {rssi} dBm | Distance: {distance:.2f} m"
    print(msg)
    logging.info(msg)

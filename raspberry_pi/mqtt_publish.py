import paho.mqtt.client as mqtt
import json
import os
from dotenv import load_dotenv

load_dotenv()

MQTT_BROKER = os.getenv("MQTT_BROKER")
MQTT_PORT = int(os.getenv("MQTT_PORT", 1883))
MQTT_TOPIC = os.getenv("MQTT_TOPIC", "home/tracker")

client = mqtt.Client()
client.connect(MQTT_BROKER, MQTT_PORT, 60)

def publish_beacon(beacon_mac, source_ip, rssi, distance):
    payload = {
        "beacon_mac": beacon_mac,
        "source_ip": source_ip,
        "rssi": rssi,
        "distance": round(distance, 2)
    }
    client.publish(MQTT_TOPIC, json.dumps(payload))

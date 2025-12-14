import json
import os
import paho.mqtt.client as mqtt
from flask import Flask, render_template, jsonify
from dotenv import load_dotenv
from database import (
    get_all_pi_access_points,
    beacon_exists,
    insert_beacon_log,
    update_beacon_position,
    get_all_beacons_with_positions,
    get_all_pis
)

load_dotenv()

MQTT_BROKER = os.getenv("MQTT_BROKER", "127.0.0.1")
MQTT_PORT = int(os.getenv("MQTT_PORT", 1883))
MQTT_TOPIC = os.getenv("MQTT_TOPIC", "home/tracker")

pi_map = get_all_pi_access_points()
print("Loaded Pis:", pi_map)

# -----------------------
# MQTT callbacks
# -----------------------
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT broker:", MQTT_BROKER)
        client.subscribe(MQTT_TOPIC)
        print(f"Subscribed to topic: {MQTT_TOPIC}")
    else:
        print("Failed to connect, rc=", rc)


def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        beacon_mac = data.get("beacon_mac")
        source_ip = data.get("source_ip")
        rssi = data.get("rssi")
        distance = data.get("distance")

        if not source_ip or source_ip not in pi_map:
            print("Unknown Pi:", source_ip)
            return

        if not beacon_exists(beacon_mac):
            print("Ignoring unknown beacon:", beacon_mac)
            return

        pi_id = pi_map[source_ip]
        print(f"[{source_ip} -> Pi {pi_id}] {beacon_mac} | RSSI={rssi}, Distance={distance}")

        insert_beacon_log(beacon_mac, pi_id, rssi, distance)
        update_beacon_position(beacon_mac)

    except Exception as e:
        print("Error processing message:", e)

# -----------------------
# Flask API
# -----------------------
app = Flask(__name__)

@app.route("/")
def dashboard():
    return render_template("index.html")

@app.route("/api/beacons")
def get_beacons():
    return jsonify(get_all_beacons_with_positions())


@app.route("/api/pis")
def get_pis():
    return jsonify(get_all_pis())

# -----------------------
# Run Flask + MQTT
# -----------------------
import threading

def run_mqtt():
    mqtt_client.loop_forever()


def run_flask():
    app.run(host="0.0.0.0", port=5000, debug=False)


if __name__ == "__main__":
    mqtt_client = mqtt.Client(client_id="central_listener")
    mqtt_client.on_connect = on_connect
    mqtt_client.on_message = on_message
    mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)

    t1 = threading.Thread(target=run_mqtt)
    t2 = threading.Thread(target=run_flask)
    t1.start()
    t2.start()

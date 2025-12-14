# Raspberry Pi BLE Access Point
Turn your Raspberry Pi into a BLE access point for the **Smart Thing Tracker** project. This system scans nearby ESP32 beacons, logs signal strength, estimates distances, and can publish data to a central MQTT server.

## Setup
1. **Install dependencies**
```bash
python3 -m venv bt-env
source ./bt-env/bin/activate
sudo apt update
sudo apt install build-essential python3-dev libglib2.0-dev
pip install bluepy paho-mqtt python-dotenv
sudo systemctl enable bluetooth
sudo systemctl start bluetooth
# MQTT
sudo apt update
sudo apt install mosquitto mosquitto-clients -y
sudo systemctl enable mosquitto
sudo systemctl start mosquitto
sudo systemctl status mosquitto
# Allow MQTT (port 1883) for IPv4
sudo apt update
sudo apt install ufw
sudo ufw enable
sudo ufw allow 1883/tcp
sudo ufw status
```

Verify Connection, MQTT
```bash
# Check if it’s listening on the right IP/port
sudo netstat -tulnp | grep 1883
# You should see something like:
# tcp        0      0 0.0.0.0:1883        0.0.0.0:*       LISTEN      31117/mosquitto

# Test locally on the same Pi
# Terminal 1
mosquitto_sub -h 127.0.0.1 -t home/tracker

# Terminal 2
mosquitto_pub -h 127.0.0.1 -t home/tracker -m '{"test":123}'
# If this works, the broker is fine.
```

2. **Configure Wi-Fi / Network (Optional)** 
```bash
chmod +x network_config.sh
./network_config.sh
```
Edit the script to set your SSID, password, and optional static IP.

3. **Configure .env file**
Check your IP:
```bash
hostname -I
```

Create or edit .env in the same folder:
```bash
# Beacon Info
BEACON_MAC=68:50:BD:1E:03:3B
BEACON_UUID=841d8ae8-bb90-48c8-846e-69590554d25d
BEACON_MAJOR=1
BEACON_MINOR=1
TX_POWER=-59

# MQTT Config
MQTT_BROKER=127.0.0.1
MQTT_PORT=1883
MQTT_TOPIC=home/tracker
```
Adjust MAC, UUID, and MQTT settings as needed.

4. **Running the Scanner**
a. Ensure .env is configured correctly.
b. Start the BLE scanner:
```bash
# inside raspberry_pi folder
sudo ../bt-env/bin/python3 scanner.py
```
c. View logs for detected beacons:
```bash
cat logs/scanner.log
```
d. Publish beacon data to MQTT:
```bash
python3 mqtt_publish.py
```
# Smart Thing Tracker – Server Setup
This guide explains how to set up the central server for the Smart Thing Tracker project, including MySQL, MQTT, and the Python server script.

## **1. Prerequisites**
- Linux/macOS server or Raspberry Pi
- Python 3.11+
- MySQL server
- MQTT broker

## **2. Setup**
```bash
python3 -m venv venv
source venv/bin/activate
pip install paho-mqtt python-dotenv mysql-connector-python numpy scipy flask
# Install mosquitto
brew install mosquitto
# Run mosquitto
mosquitto
```

Verify Connection, MQTT
```bash
# Test locally on the same Pi
# Terminal 1
mosquitto_sub -h 127.0.0.1 -t home/tracker

# Terminal 2
mosquitto_pub -h 127.0.0.1 -t home/tracker -m '{"test":123}'
# If this works, the broker is fine.

# Test connectivity from mqtt client in pc to pi
# In Pi
mosquitto_sub -h 127.0.0.1 -t home/tracker

# In your PC
mosquitto_pub -h <raspberry_pi_ip> -t home/tracker -m '{"beacon_id":"1-1","rssi":-50,"distance":0.5}'
```

## **3. Configure Environment Variables**
Create a .env file in the server folder:
```bash
# MQTT Configuration
MQTT_BROKER=<Raspberry_PI_IP_ADDRESS>
MQTT_PORT=1883
MQTT_TOPIC=home/tracker

# MySQL Configuration
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=beacon_tracker
```
Note: Update DB_PASSWORD and MQTT_BROKER if your server is remote.

## **4. Run the initialization SQL (init_sql.sql) to create database and tables**
- Verify tables:
```bash
USE beacon_tracker;
SHOW TABLES;
```

- Insert Access Point
```bash
INSERT INTO pi_access_points (name, ip_address, location_desc, x, y)
VALUES 
('LivingRoomPi', '192.168.2.23', 'Living room near TV', 0, 0),
('KitchenPi', '192.168.2.24', 'Kitchen near fridge', 5, 2),
('WashroomPi', '192.168.2.25', 'Washroom near toilet', 7, 7);
```

- Insert a beacon entry (if it doesn’t exist yet):
```bash
INSERT INTO beacons (mac_address, uuid, major, minor, name)
VALUES
('E8:06:90:95:72:B1', '841d8ae8-bb90-48c8-846e-69590554d25d', 1, 1, 'Key Tracker 1');
```

## **5. Run Server Script (mqtt_server.py)**
```bash
# Make sure in pi, you have run
mosquitto_sub -h 127.0.0.1 -t home/tracker

# In PC
source venv/bin/activate
./venv/bin/python3 central_tracker.py
```
The server will subscribe to the MQTT topic and automatically insert received beacon data into MySQL.

Check the console for log messages when beacons send data.

Check MySQL:
```bash
SELECT * FROM beacon_log ORDER BY detected_at DESC;
```

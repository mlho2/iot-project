# Smart Thing Tracker
A custom IoT solution to track everyday items (keys, wallets, remotes) using BLE beacons and Raspberry Pi access points. This project provides real-time tracking, geofencing alerts, and a user-friendly dashboard.

## **Features**
- BLE iBeacons attached to items for real-time tracking
- Raspberry Pi access points to detect beacons and measure RSSI
- Distance estimation from RSSI for approximate location
- MQTT support to send data to central server
- Logs for historical tracking and debugging
- Dashboard (web or mobile) for visualization and notifications

## **Requirements**
- **Hardware:**
  - ESP32-S3 for BLE beacons
  - Raspberry Pi 5 for access points
  - USB power or battery pack
  - Wi-Fi or Ethernet network

- **Software:**
  - Arduino IDE for ESP32 code
  - Python 3.x on Raspberry Pi
  - MQTT broker (optional, e.g., Mosquitto)
  - Python libraries: see `requirements.txt`

## **Setup Guide**
### 1. ESP32 Beacon
- Navigate to `hardware/esp32/`
- Follow instructions in `README.md`
- Flash `beacon.ino` to your ESP32 board

### 2. Raspberry Pi Access Point
- Navigate to `hardware/raspberry_pi/`
- Follow `setup.md` to install dependencies and configure Wi-Fi
- Navigate to `raspberry_pi/`
- Follow `setup.md` to install dependencies and run the services

### 3. Central Server & Dashboard
- Aggregate beacon data via MQTT or database
- Visualize last known locations and geofencing alerts

## **Usage**
1. Power on ESP32 beacon and Raspberry Pi access points
2. Ensure network connection and MQTT broker is running
3. Run `scanner.py` on each Raspberry Pi
4. View logs in `hardware/raspberry_pi/logs/scanner.log`
5. Access dashboard for real-time visualization
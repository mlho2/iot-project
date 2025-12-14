# ESP32 BLE Beacon - Smart Thing Tracker
This folder contains the Arduino/ESP32 code for creating a BLE iBeacon that can be detected by Raspberry Pi access points in the Smart Thing Tracker project.

## **Contents**

- `beacon.ino` – Arduino sketch for ESP32-S3 to broadcast iBeacon signals.
- `README.md` – This documentation.

## **Requirements**
- **Hardware**
  - ESP32-S3 development board
  - USB cable to connect ESP32 to your computer
  - Optional: Battery pack if using portable deployment

- **Software**
  - Arduino IDE (version ≥ 2.1.0 recommended)
  - ESP32 board package installed in Arduino IDE
  - Required libraries:
    - `BLEDevice`
    - `BLEUtils`
    - `BLEServer`
    - `BLEBeacon`
    - `BLEAdvertising`

## **Setup Instructions**
1. **Install Arduino IDE**
   - Download from [Arduino official website](https://www.arduino.cc/en/software).

2. **Install ESP32 Board**
   - In Arduino IDE: `File -> Preferences -> Additional Boards Manager URLs` add:
     ```
     https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
     ```
   - Open `Tools -> Board -> Boards Manager`, search for ESP32, and install.

3. **Install Required Libraries**
   - In Arduino IDE: `Sketch -> Include Library -> Manage Libraries...`
   - Search and install:
     - `BLEDevice`
     - `BLEUtils`
     - `BLEServer`
     - `BLEBeacon`
     - `BLEAdvertising`

4. **Connect ESP32**
   - Plug your ESP32-S3 into your computer via USB.
   - Select the correct board and port in Arduino IDE:  
     `Tools -> Board -> ESP32-S3 Dev Module`  
     `Tools -> Port -> COMx` (Windows) / `/dev/ttyUSBx` (Linux/Mac)

5. **Upload Code**
   - Open `beacon.ino`.
   - Click the **Upload** button.
   - Wait for “Done uploading”.

## **Configuration**
- Edit the following in `beacon.ino` as needed:

```cpp
#define BEACON_UUID "841d8ae8-bb90-48c8-846e-69590554d25d"
#define BEACON_MAJOR 1
#define BEACON_MINOR 1
#define BEACON_TX_POWER 0xC5   // -59 dBm
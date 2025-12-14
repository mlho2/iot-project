#include <BLEDevice.h>
#include <BLEUtils.h>
#include <BLEServer.h>
#include <BLEBeacon.h>
#include <BLEAdvertising.h>

#define CONFIG_BT_NIMBLE_ENABLED true
#define BEACON_UUID "841d8ae8-bb90-48c8-846e-69590554d25d"
#define BEACON_MAJOR 1
#define BEACON_MINOR 1
#define BEACON_TX_POWER 0xC5

void setup() {
  Serial.begin(115200);
  delay(1000);
  Serial.println("ESP32-S3 iBeacon starting...");

  BLEDevice::init("CS437 IOT Final Project");
  BLEDevice::setPower(ESP_PWR_LVL_P9);
  BLEServer *pServer = BLEDevice::createServer();
  Serial.print("My BLE MAC Address: ");
  Serial.println(BLEDevice::getAddress().toString().c_str());

  BLEBeacon beacon;
  beacon.setManufacturerId(0x004C);        // Apple
  beacon.setProximityUUID(BLEUUID(BEACON_UUID));
  beacon.setMajor(BEACON_MAJOR);
  beacon.setMinor(BEACON_MINOR);
  beacon.setSignalPower(BEACON_TX_POWER);

  BLEAdvertisementData adv;
  adv.setFlags(0x04);
  adv.setManufacturerData(beacon.getData());

  BLEAdvertising *pAdvertising = BLEDevice::getAdvertising();
  pAdvertising->setScanResponse(false);
  pAdvertising->setAdvertisementData(adv);
  pAdvertising->setMinInterval(0x00A0);
  pAdvertising->setMaxInterval(0x00F0);

  pAdvertising->start();
  Serial.println("iBeacon advertising...");
}

void loop() {
  delay(30000);
  Serial.println("Still broadcasting...");
}

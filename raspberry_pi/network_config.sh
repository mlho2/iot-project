#!/bin/bash
# Connect to Wi-Fi with static IP
SSID="YourWiFiSSID"
PASSWORD="YourWiFiPassword"
STATIC_IP="192.168.1.150"
GATEWAY="192.168.1.1"
DNS="8.8.8.8"

sudo nmcli dev wifi connect "$SSID" password "$PASSWORD"
sudo nmcli con modify "WIFI connection" ipv4.addresses "$STATIC_IP/24" ipv4.gateway "$GATEWAY" ipv4.dns "$DNS" ipv4.method manual
sudo nmcli con up "WIFI connection"
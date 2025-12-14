-- =============================
-- Database: beacon_tracker
-- =============================
CREATE DATABASE IF NOT EXISTS beacon_tracker;
USE beacon_tracker;

-- =============================
-- Table: beacons
-- =============================
CREATE TABLE IF NOT EXISTS beacons (
    id INT AUTO_INCREMENT PRIMARY KEY,
    mac_address VARCHAR(17) NOT NULL,
    uuid VARCHAR(36) DEFAULT NULL,
    major INT DEFAULT NULL,
    minor INT DEFAULT NULL,
    name VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY (mac_address)
);

-- =============================
-- Table: pi_access_points
-- =============================
CREATE TABLE IF NOT EXISTS pi_access_points (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    ip_address VARCHAR(45) NOT NULL,
    location_desc VARCHAR(100) DEFAULT NULL,
    x FLOAT DEFAULT NULL,
    y FLOAT DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY (ip_address)
);

-- =============================
-- Table: beacon_log
-- =============================
CREATE TABLE IF NOT EXISTS beacon_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    beacon_mac VARCHAR(17) NOT NULL,
    pi_id INT NOT NULL,
    rssi INT NOT NULL,
    distance FLOAT NOT NULL,
    detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (pi_id) REFERENCES pi_access_points(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- =============================
-- Table: beacon_positions
-- =============================
CREATE TABLE IF NOT EXISTS beacon_positions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    beacon_mac VARCHAR(17) NOT NULL UNIQUE,
    x FLOAT DEFAULT NULL,
    y FLOAT DEFAULT NULL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
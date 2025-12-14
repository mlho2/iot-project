# database.py
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os
import numpy as np
from scipy.optimize import least_squares

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "beacon_tracker")

def get_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

def insert_beacon_log(beacon_mac, pi_id, rssi, distance):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO beacon_log (beacon_mac, pi_id, rssi, distance)
            VALUES (%s, %s, %s, %s)
        """, (beacon_mac, pi_id, rssi, distance))
        conn.commit()
    except Error as e:
        print("Error inserting beacon log:", e)
    finally:
        cursor.close()
        conn.close()

def get_all_pi_access_points():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT ip_address, id FROM pi_access_points")
        rows = cursor.fetchall()  # list of tuples
        return {ip: pi_id for ip, pi_id in rows}  # convert to dict
    except Error as e:
        print("Error fetching Pi access points:", e)
        return {}
    finally:
        cursor.close()
        conn.close()

def get_pi_id_by_ip(ip_address):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id FROM pi_access_points
            WHERE ip_address = %s
            LIMIT 1
        """, (ip_address,))
        row = cursor.fetchone()
        return row[0] if row else None
    except Error as e:
        print("Error fetching Pi ID:", e)
        return None
    finally:
        cursor.close()
        conn.close()

def beacon_exists(mac):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM beacons WHERE mac_address=%s LIMIT 1", (mac,))
        return cursor.fetchone() is not None
    except Exception as e:
        print("Beacon check error:", e)
        return False
    finally:
        cursor.close()
        conn.close()

def get_latest_beacon_distances(beacon_mac):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT bl.pi_id, bl.distance
            FROM beacon_log bl
            INNER JOIN (
                SELECT pi_id, MAX(detected_at) AS last_seen
                FROM beacon_log
                WHERE beacon_mac = %s
                GROUP BY pi_id
            ) latest
            ON bl.pi_id = latest.pi_id AND bl.detected_at = latest.last_seen
            WHERE bl.beacon_mac = %s
        """, (beacon_mac, beacon_mac))

        rows = cursor.fetchall()
        return rows
    except Exception as e:
        print("Error fetching latest beacon distances:", e)
        return []
    finally:
        cursor.close()
        conn.close()

def update_beacon_position(beacon_mac):
    distances_data = get_latest_beacon_distances(beacon_mac)
    print(f"Distances: {distances_data}")
    if len(distances_data) < 3:
        print(f"Not enough Pis to estimate position for {beacon_mac}")
        return

    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        pi_ids = [r['pi_id'] for r in distances_data]
        distances = np.array([r['distance'] for r in distances_data])

        cursor.execute(f"""
            SELECT id, x, y
            FROM pi_access_points
            WHERE id IN ({','.join(['%s']*len(pi_ids))})
        """, tuple(pi_ids))
        pis = cursor.fetchall()
        pis_coords = np.array([[p['x'], p['y']] for p in pis])

        # Trilateration
        def fun(pos):
            return np.sqrt((pis_coords[:,0]-pos[0])**2 + (pis_coords[:,1]-pos[1])**2) - distances

        res = least_squares(fun, x0=(0,0))
        x, y = res.x
        print(f"Estimated position for {beacon_mac}: x={x}, y={y}")

        # Insert or update
        cursor.execute("""
            INSERT INTO beacon_positions (beacon_mac, x, y)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE
                x = VALUES(x),
                y = VALUES(y)
        """, (beacon_mac, x, y))
        conn.commit()
        print(f"Beacon position updated for {beacon_mac}")

    except Exception as e:
        print("Error updating beacon position:", e)
    finally:
        cursor.close()
        conn.close()

def get_all_beacons_with_positions():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT b.mac_address, b.name, bp.x, bp.y, bp.updated_at
            FROM beacon_positions bp
            JOIN beacons b ON bp.beacon_mac = b.mac_address
        """)
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()


def get_all_pis():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, name, x, y FROM pi_access_points")
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()
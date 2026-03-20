from datetime import datetime
from app.database.db import get_connection


def register_user(user_id, name):
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        INSERT OR IGNORE INTO users (id, name)
        VALUES (?, ?)
        """, (user_id, name))


def start_sleep(user_id):
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        SELECT id FROM sleep_records
        WHERE user_id = ? AND wake_time IS NULL
        """, (user_id,))

        if cursor.fetchone():
            return False

        cursor.execute("""
        INSERT INTO sleep_records (user_id, sleep_time)
        VALUES (?, ?)
        """, (user_id, datetime.now()))

        return True


def end_sleep(user_id):
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        SELECT id, sleep_time FROM sleep_records
        WHERE user_id = ? AND wake_time IS NULL
        ORDER BY sleep_time DESC LIMIT 1
        """, (user_id,))

        record = cursor.fetchone()
        if not record:
            return None

        record_id, sleep_time = record
        wake_time = datetime.now()

        cursor.execute("""
        UPDATE sleep_records
        SET wake_time = ?
        WHERE id = ?
        """, (wake_time, record_id))

        sleep_time = datetime.fromisoformat(sleep_time)

        return sleep_time, wake_time


def set_sleep_quality(user_id, rating):
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        SELECT id FROM sleep_records
        WHERE user_id = ? AND sleep_quality IS NULL AND wake_time IS NOT NULL
        ORDER BY wake_time DESC LIMIT 1
        """, (user_id,))

        record = cursor.fetchone()
        if not record:
            return False

        cursor.execute("""
        UPDATE sleep_records
        SET sleep_quality = ?
        WHERE id = ?
        """, (rating, record[0]))

        return True


def get_stats(user_id):
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        SELECT 
            COUNT(*),
            AVG(sleep_quality),
            AVG((julianday(wake_time) - julianday(sleep_time)) * 24)
        FROM sleep_records
        WHERE user_id = ?
        """, (user_id,))

        return cursor.fetchone()


def get_history(user_id):
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        SELECT sleep_time, wake_time, sleep_quality
        FROM sleep_records
        WHERE user_id = ? AND wake_time IS NOT NULL
        ORDER BY sleep_time DESC
        LIMIT 5
        """, (user_id,))

        return cursor.fetchall()
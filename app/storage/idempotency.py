
import sqlite3
import json

from pathlib import Path


DB_PATH = Path(__file__).resolve().parents[2] / "agent.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH, timeout=10)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    """Create the action tracking table."""

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS email_actions (
                email_id TEXT NOT NULL,
                action TEXT NOT NULL,
                status TEXT NOT NULL,
                result_json TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (email_id, action)
            )
        """)


def claim_action(email_id: str, action: str) -> bool:
    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO email_actions (
                email_id, action, status
            )
            VALUES (?, ?, 'in_progress')
            ON CONFLICT(email_id, action)
            DO UPDATE SET
                status = 'in_progress',
                updated_at = CURRENT_TIMESTAMP
            WHERE email_actions.status = 'failed'
        """, (email_id, action))

        return cursor.rowcount == 1


def complete_action(email_id: str, action: str, result: dict):
    with get_connection() as connection:
        connection.execute("""
            UPDATE email_actions
            SET status = 'completed',
                result_json = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE email_id = ? AND action = ?
        """, (json.dumps(result), email_id, action))

        

def fail_action(email_id: str, action: str):
    """Mark an action as failed."""

    with get_connection() as connection:
        connection.execute("""
            UPDATE email_actions
            SET status = 'failed',
                updated_at = CURRENT_TIMESTAMP
            WHERE email_id = ? AND action = ?
        """, (email_id, action))

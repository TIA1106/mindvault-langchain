
import sqlite3
import json
import os


# Store the database in the main MindVault project folder.
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATABASE_PATH = os.path.join(
    BASE_DIR,
    "mindvault.db"
)


def get_connection():
    """Create a connection to the SQLite database."""

    return sqlite3.connect(DATABASE_PATH)


def init_db():
    """Create the chats table if it does not exist."""

    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS chats (
                chat_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                messages TEXT NOT NULL
            )
            """
        )

        connection.commit()


def save_chat(chat_id, chat):
    """Save or update a conversation."""

    messages_json = json.dumps(
        chat.get("messages", []),
        ensure_ascii=False
    )

    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO chats (chat_id, title, messages)
            VALUES (?, ?, ?)

            ON CONFLICT(chat_id)
            DO UPDATE SET
                title = excluded.title,
                messages = excluded.messages
            """,
            (
                chat_id,
                chat.get("title", "New chat"),
                messages_json
            )
        )

        connection.commit()


def load_chats():
    """Load all saved conversations."""

    chats = {}

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT chat_id, title, messages
            FROM chats
            ORDER BY rowid ASC
            """
        ).fetchall()

    for chat_id, title, messages_json in rows:
        chats[chat_id] = {
            "title": title,
            "messages": json.loads(messages_json)
        }

    return chats



def delete_chat(chat_id):
    """Permanently delete one conversation from SQLite."""

    with get_connection() as connection:
        connection.execute(
            "DELETE FROM chats WHERE chat_id = ?",
            (chat_id,)
        )
        connection.commit()

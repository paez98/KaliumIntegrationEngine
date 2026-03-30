import sqlite3
from pathlib import Path
from contextlib import contextmanager

DATABASE_PATH = Path(__file__).parent.parent.parent / "kalium_data.db"


@contextmanager
def get_connection_db():
    """Context manager para manejo seguro de las conexiones."""
    conn = sqlite3.connect(str(DATABASE_PATH))
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()


def db_up():
    with get_connection_db() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS external_records (
                id TEXT PRIMARY KEY,
                source TEXT NOT NULL,
                raw_data TEXT NOT NULL,
                processed_data TEXT,
                status TEXT NOT NULL DEFAULT 'PENDING' 
                    CHECK(status IN ('PENDING', 'PROCESSED', 'FAILED')),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                
            )
        """)
        conn.commit()

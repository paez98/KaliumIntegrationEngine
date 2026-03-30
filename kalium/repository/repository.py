from kalium.core.db import get_connection_db
from kalium.models.external_record import ExternalRecord, RecordStatus


class ExternalRepository:
    def __init__(self):
        self.connection = get_connection_db

    def save(self, record: ExternalRecord):
        with self.connection() as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO external_records
                    (id, source, raw_data, processed_data, status, created_at)
                VALUES
                    (:id, :source, :raw_data, :processed_data, :status, :created_at)
                """,
                record.to_dict(),
            )

    def get_all(self) -> list[ExternalRecord]:
        with self.connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM external_records ORDER BY created_at")
            rows = cursor.fetchall()
            return [ExternalRecord.from_dict(dict(row)) for row in rows]

    def get_by_id(self, record_id: str) -> ExternalRecord | None:
        
        with self.connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM external_records WHERE id = ?", (record_id,))
            row = cursor.fetchone()

            if row:
                return ExternalRecord.from_dict(dict(row))
            return None

    def get_by_status(self, status: RecordStatus) -> list[ExternalRecord]:
        with self.connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM external_records WHERE status = ? ORDER BY created_at",
                (status.value,),
            )
            rows = cursor.fetchall()
            return [ExternalRecord.from_dict(dict(row)) for row in rows]

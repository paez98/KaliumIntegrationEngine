

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any


class RecordStatus(Enum):

    PENDING = "PENDING"
    PROCESSED = "PROCESSED"
    FAILED = "FAILED"


@dataclass
class ExternalRecord:
    
    id: str
    source: str
    raw_data: dict[str, Any]
    processed_data: dict[str, Any] | None = None
    status: RecordStatus = RecordStatus.PENDING
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def to_dict(self) -> dict[str, Any]:
        """Serializa el registro a un diccionario plano para SQLite."""
        return {
            "id": self.id,
            "source": self.source,
            "raw_data": json.dumps(self.raw_data, ensure_ascii=False),
            "processed_data": (
                json.dumps(self.processed_data, ensure_ascii=False)
                if self.processed_data is not None
                else None
            ),
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ExternalRecord":

        return cls(
            id=data["id"],
            source=data["source"],
            raw_data=json.loads(data["raw_data"]),
            processed_data=(
                json.loads(data["processed_data"])
                if data.get("processed_data") is not None
                else None
            ),
            status=RecordStatus(data["status"]),
            created_at=datetime.fromisoformat(data["created_at"]),
        )

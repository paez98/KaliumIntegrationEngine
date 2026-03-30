from typing import Optional
from kalium.repository.repository import ExternalRepository
from kalium.models.external_record import ExternalRecord, RecordStatus


class StoreData:
    def __init__(self):
        self.repository = ExternalRepository()

    def save_data(self, data: ExternalRecord):
        self.repository.save(data)

    def get_store_data(
        self, record_id: Optional[str] = None, status: Optional[RecordStatus] = None
    ):
        if record_id:
            record = self.repository.get_by_id(record_id)
            return record

        if status:
            record = self.repository.get_by_status(status)
            return record

        return self.repository.get_all()

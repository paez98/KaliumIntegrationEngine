from kalium.models.external_record import ExternalRecord, RecordStatus
from kalium.modules.extract.fetch_data import fetchExternalData
from kalium.modules.load.store_data import StoreData
from kalium.modules.transform.transform_data import transform_data
from kalium.modules.validator.record_validator import validate_record
from kalium.core.db import db_up
from kalium.core.logger import get_logger

logger = get_logger(__name__)


class IntegrationManager:

    def __init__(self, store_service) -> None:

        db_up()

        self.store_service = store_service

    def run_kalium_pipeline(self) -> None:
        
        logger.info("=" * 50)
        logger.info("🚀 INICIANDO PIPELINE KALIUM (Manual)")
        logger.info("=" * 50)

        # ─── EXTRAER ──────────────────────────────────────────────────────────
        raw_records = fetchExternalData()
        logger.info(f"📦 Se obtuvieron {len(raw_records)} registros de la fuente externa.")

        # ─── PROCESAR ─────────────────────────────────────────────────────────
        for raw in raw_records:
            record_id = raw["id"]
            source = raw["source"]
            data = raw.get("data", {})

            logger.info(f"🔄 Procesando registro: {record_id} [{source}]")

            # Instanciamos el modelo inicial en PENDING
            record = ExternalRecord(
                id=record_id,
                source=source,
                raw_data=data,
            )

            # ─── VALIDAR ──────────────────────────────────────────────────────
            is_valid, errors = validate_record(data, source)

            if not is_valid:
                record.status = RecordStatus.FAILED
                record.processed_data = {"errors": errors}
                self.store_service.save_data(record)
                logger.warning(f"   ❌ FAILED: Datos de validación incompletos o erróneos.")
                continue  # Saltamos al siguiente registro

            # ─── TRANSFORMAR ──────────────────────────────────────────────────

            try:
                processed = transform_data(data, source)
                record.processed_data = processed
                record.status = RecordStatus.PROCESSED
                logger.info(f"   ✅ PROCESSED: Validación y Transformación exitosa.")

            except Exception as e:
                record.status = RecordStatus.FAILED
                record.processed_data = {"errors": [str(e)]}
                logger.error(f"   ❌ FAILED: Error al transformar ({e})")

            # ─── CARGAR (LOAD) ────────────────────────────────────────────────
            self.store_service.save_data(record)

        # ─── REPORTE FINAL ────────────────────────────────────────────────────
        self._print_summary()

    def _print_summary(self) -> None:
        """Consulta el repositorio y muestra un resumen."""
        logger.info("=" * 50)
        logger.info("📊 RESUMEN FINAL DEL PIPELINE")
        logger.info("=" * 50)

        all_records = self.store_service.get_store_data()
        processed = self.store_service.get_store_data(status=RecordStatus.PROCESSED)
        failed = self.store_service.get_store_data(status=RecordStatus.FAILED)

        logger.info(f"Total de registros procesados : {len(all_records)}")
        logger.info(f"   ✅ Exitosos (PROCESSED)    : {len(processed)}")
        logger.warning(f"   ❌ Fallidos (FAILED)       : {len(failed)}")
        logger.info("=" * 50)

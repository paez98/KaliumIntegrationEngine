from kalium.pipeline.integration_manager import IntegrationManager
from kalium.modules.load.store_data import StoreData
from kalium.core.logger import get_logger

logger = get_logger(__name__)

def main():
    logger.info("[Kalium] IEngine Ejecutandose")

    manager = IntegrationManager(store_service=StoreData())
    manager.run_kalium_pipeline()


if __name__ == "__main__":
    main()

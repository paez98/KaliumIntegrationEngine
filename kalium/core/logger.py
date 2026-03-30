import logging
import sys

def get_logger(name: str = "kalium_logger") -> logging.Logger:
    """Configura y retorna el logger principal para el sistema."""
    logger = logging.getLogger(name)

    if not logger.handlers:
        logger.setLevel(logging.INFO)

        # Configurar salida a consola
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)

        # Opcional: Configurar salida a archivo si se desea persistir logs a futuro
        # file_handler = logging.FileHandler('kalium.log')
        # file_handler.setLevel(logging.INFO)

        # Formateador (Fecha, Nivel, Mensaje)
        formatter = logging.Formatter(
            fmt='%(asctime)s | %(levelname)-8s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        console_handler.setFormatter(formatter)
        # file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        # logger.addHandler(file_handler)

    return logger

from config.settings import APP_NAME, DEBUG
from core.logger import logger
from database.database import init_database
from services.avito_service import AvitoService


def main() -> None:
    logger.info(f"{APP_NAME} запущен")

    if DEBUG:
        logger.info("Режим отладки включён")

    init_database()
    logger.info("База данных готова")

    service = AvitoService()
    service.start()

    logger.info("Работа приложения завершена")


if __name__ == "__main__":
    main()
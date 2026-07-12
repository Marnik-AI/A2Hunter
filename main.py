from config.settings import APP_NAME, DEBUG
from core.logger import logger
from database.database import init_database
from services.avito_service import AvitoService
from ai.pipeline import run_pipeline


def run_parser() -> None:
    """Запускает старый режим A2Hunter — сбор объявлений."""
    logger.info(f"{APP_NAME} запущен")

    if DEBUG:
        logger.info("Режим отладки включён")

    init_database()
    logger.info("База данных готова")

    service = AvitoService()
    service.run()

    logger.info("Работа приложения завершена")


def main() -> None:
    print("\nA2Hunter AI")1
    print("1 — Запустить AI-анализ недвижимости")
    print("2 — Запустить старый парсер A2Hunter")

    choice = input("\nВыберите режим работы: ").strip()

    if choice == "1":
        run_pipeline()
    elif choice == "2":
        run_parser()
    else:
        print("Неверный выбор. Запустите программу ещё раз.")


if __name__ == "__main__":
    main()
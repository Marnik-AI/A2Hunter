from config.settings import APP_NAME, DEBUG
from core.logger import logger
from database.database import init_database
from services.avito_service import AvitoService
from ai.pipeline import run_pipeline
from ai.visualization import show_saved_visualizations


def main() -> None:
    """Главное меню приложения A2Hunter AI."""

    while True:
        print("\n" + "=" * 55)
        print("A2Hunter AI")
        print("Интеллектуальный анализ объектов недвижимости")
        print("=" * 55)

        print("1 — Запустить полный AI-анализ")
        print("2 — Просмотреть сохранённые графики")
        print("3 — Запустить старый парсер A2Hunter")
        print("0 — Выйти")

        choice = input("\nВыберите режим работы: ").strip()

        if choice == "1":
            run_pipeline()

            show_choice = input(
                "\nОткрыть полученные графики? (да/нет): "
            ).strip().lower()

            if show_choice in {"да", "д", "yes", "y"}:
                show_saved_visualizations()

        elif choice == "2":
            show_saved_visualizations()

        elif choice == "3":
            run_parser()

        elif choice == "0":
            print("\nРабота A2Hunter AI завершена.")
            break

        else:
            print("\nНеверный выбор. Введите 0, 1, 2 или 3.")


if __name__ == "__main__":
    main()
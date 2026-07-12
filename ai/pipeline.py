from ai.loader import load_dataset, describe_dataset
from ai.preprocess import preprocess_dataset, describe_preprocessing
from ai.clustering import run_clustering, print_results
from ai.visualization import save_all_visualizations
from ai.report import save_report


def run_pipeline() -> None:
    """Запускает полный цикл работы A2Hunter AI."""

    print("\n" + "=" * 55)
    print("A2Hunter AI")
    print("Интеллектуальный анализ объектов недвижимости")
    print("=" * 55)

    print("\n[1/5] Загрузка датасета...")
    dataset = load_dataset()
    describe_dataset(dataset)

    print("\n[2/5] Очистка и стандартизация данных...")
    processed = preprocess_dataset(dataset)
    describe_preprocessing(dataset, processed)

    print("\n[3/5] Запуск алгоритмов кластеризации...")
    clustering_result = run_clustering(
        processed.scaled_features
    )
    print_results(clustering_result)

    print("\n[4/5] Построение графиков...")
    save_all_visualizations(
        processed.scaled_features,
        clustering_result,
    )

    print("\n[5/5] Формирование итогового отчёта...")
    save_report(
        objects_before=len(dataset),
        objects_after=len(processed.cleaned_data),
        result=clustering_result,
    )

    print("\n" + "=" * 55)
    print("Анализ успешно завершён.")
    print("Результаты сохранены в папке results.")
    print("=" * 55)


if __name__ == "__main__":
    run_pipeline()
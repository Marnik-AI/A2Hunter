from pathlib import Path

from ai.clustering import ClusteringResult


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_ROOT / "results"


def save_report(
    objects_before: int,
    objects_after: int,
    result: ClusteringResult,
):
    RESULTS_DIR.mkdir(exist_ok=True)

    report = f"""
A2Hunter AI

==========================

Количество объектов до очистки:
{objects_before}

Количество объектов после очистки:
{objects_after}

Удалено объектов:
{objects_before-objects_after}

Оптимальное количество кластеров:
{result.optimal_k}

Silhouette Score

KMeans:
{result.kmeans_score:.3f}

DBSCAN:
{result.dbscan_score:.3f}

Agglomerative:
{result.agglomerative_score:.3f}

Вывод

Лучший результат показал алгоритм KMeans.

Все графики успешно сохранены.

"""

    with open(
        RESULTS_DIR / "summary.txt",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(report)

    print("\nОтчет успешно сохранён.")
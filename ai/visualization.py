from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

from ai.clustering import ClusteringResult


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_ROOT / "results"


def ensure_results_directory() -> None:
    """Создаёт папку results, если она ещё не существует."""
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def build_elbow_chart(
    scaled_features: pd.DataFrame,
    max_k: int = 8,
) -> Path:
    """Строит график метода локтя для K-Means."""
    ensure_results_directory()

    k_values = list(range(1, max_k + 1))
    inertia_values = []

    for k in k_values:
        model = KMeans(
            n_clusters=k,
            random_state=42,
            n_init="auto",
        )
        model.fit(scaled_features)
        inertia_values.append(model.inertia_)

    output_path = RESULTS_DIR / "elbow_method.png"

    plt.figure(figsize=(9, 6))
    plt.plot(k_values, inertia_values, marker="o")
    plt.title("Метод локтя для определения количества кластеров")
    plt.xlabel("Количество кластеров K")
    plt.ylabel("Инерция")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()

    return output_path


def reduce_to_two_dimensions(
    scaled_features: pd.DataFrame,
) -> pd.DataFrame:
    """Снижает размерность признаков до двух компонент методом PCA."""
    pca = PCA(n_components=2, random_state=42)
    components = pca.fit_transform(scaled_features)

    return pd.DataFrame(
        components,
        columns=["PCA 1", "PCA 2"],
        index=scaled_features.index,
    )


def build_cluster_chart(
    pca_data: pd.DataFrame,
    labels,
    title: str,
    filename: str,
) -> Path:
    """Строит двумерный график кластеров."""
    ensure_results_directory()

    output_path = RESULTS_DIR / filename

    plt.figure(figsize=(9, 6))
    scatter = plt.scatter(
        pca_data["PCA 1"],
        pca_data["PCA 2"],
        c=labels,
        s=18,
        alpha=0.7,
    )

    plt.title(title)
    plt.xlabel("Первая главная компонента")
    plt.ylabel("Вторая главная компонента")
    plt.colorbar(scatter, label="Номер кластера")
    plt.grid(alpha=0.2)
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()

    return output_path


def build_comparison_chart(
    result: ClusteringResult,
) -> Path:
    """Строит сравнительную диаграмму силуэтных коэффициентов."""
    ensure_results_directory()

    algorithms = [
        "K-Means",
        "DBSCAN",
        "Agglomerative",
    ]
    scores = [
        result.kmeans_score,
        result.dbscan_score,
        result.agglomerative_score,
    ]

    output_path = RESULTS_DIR / "clustering_comparison.png"

    plt.figure(figsize=(9, 6))
    bars = plt.bar(algorithms, scores)

    plt.title("Сравнение методов кластеризации")
    plt.ylabel("Silhouette Score")
    plt.ylim(
        min(0, min(scores) - 0.05),
        max(scores) + 0.08,
    )
    plt.grid(axis="y", alpha=0.3)

    for bar, score in zip(bars, scores):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.01,
            f"{score:.3f}",
            ha="center",
        )

    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()

    return output_path


def save_all_visualizations(
    scaled_features: pd.DataFrame,
    result: ClusteringResult,
) -> list[Path]:
    """Формирует и сохраняет все графики проекта."""
    pca_data = reduce_to_two_dimensions(scaled_features)

    created_files = [
        build_elbow_chart(scaled_features),
        build_cluster_chart(
            pca_data,
            result.kmeans_labels,
            "Кластеризация объектов недвижимости: K-Means",
            "kmeans_clusters.png",
        ),
        build_cluster_chart(
            pca_data,
            result.dbscan_labels,
            "Кластеризация объектов недвижимости: DBSCAN",
            "dbscan_clusters.png",
        ),
        build_cluster_chart(
            pca_data,
            result.agglomerative_labels,
            "Кластеризация объектов недвижимости: Agglomerative",
            "agglomerative_clusters.png",
        ),
        build_comparison_chart(result),
    ]

    print("\n=== A2Hunter AI: визуализация ===")
    for file_path in created_files:
        print(f"Сохранён файл: {file_path.name}")

    return created_files

def show_saved_visualizations() -> None:
    """Последовательно открывает сохранённые графики."""

    graph_files = [
        ("Метод локтя", "elbow_method.png"),
        ("Кластеризация K-Means", "kmeans_clusters.png"),
        ("Кластеризация DBSCAN", "dbscan_clusters.png"),
        (
            "Агломеративная кластеризация",
            "agglomerative_clusters.png",
        ),
        (
            "Сравнение алгоритмов",
            "clustering_comparison.png",
        ),
    ]

    missing_files = [
        filename
        for _, filename in graph_files
        if not (RESULTS_DIR / filename).exists()
    ]

    if missing_files:
        print("\nНе найдены графики:")
        for filename in missing_files:
            print(f"- {filename}")

        print("Сначала запустите полный AI-анализ.")
        return

    print("\nПросмотр графиков.")
    print("Закрывайте текущее окно, чтобы открыть следующий график.")

    for title, filename in graph_files:
        image_path = RESULTS_DIR / filename
        image = plt.imread(image_path)

        plt.figure(figsize=(12, 8))
        plt.imshow(image)
        plt.axis("off")
        plt.title(title)
        plt.tight_layout()
        plt.show()
        plt.close()


if __name__ == "__main__":
    from ai.loader import load_dataset
    from ai.preprocess import preprocess_dataset
    from ai.clustering import run_clustering

    dataset = load_dataset()
    processed = preprocess_dataset(dataset)
    clustering_result = run_clustering(
        processed.scaled_features
    )

    save_all_visualizations(
        processed.scaled_features,
        clustering_result,
    )
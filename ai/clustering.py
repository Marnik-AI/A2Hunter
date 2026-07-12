from dataclasses import dataclass

import pandas as pd
from sklearn.cluster import AgglomerativeClustering, DBSCAN, KMeans
from sklearn.metrics import silhouette_score


@dataclass
class ClusteringResult:
    kmeans_labels: list
    dbscan_labels: list
    agglomerative_labels: list

    kmeans_score: float
    dbscan_score: float
    agglomerative_score: float

    optimal_k: int


def find_optimal_k(data: pd.DataFrame) -> int:
    """
    Подбор оптимального K по силуэтному коэффициенту.
    """

    best_score = -1
    best_k = 2

    for k in range(2, 9):
        model = KMeans(
            n_clusters=k,
            random_state=42,
            n_init="auto"
        )

        labels = model.fit_predict(data)

        score = silhouette_score(data, labels)

        if score > best_score:
            best_score = score
            best_k = k

    return best_k


def run_clustering(data: pd.DataFrame) -> ClusteringResult:

    optimal_k = find_optimal_k(data)

    kmeans = KMeans(
        n_clusters=optimal_k,
        random_state=42,
        n_init="auto"
    )

    kmeans_labels = kmeans.fit_predict(data)

    dbscan = DBSCAN(
        eps=1.6,
        min_samples=10
    )

    dbscan_labels = dbscan.fit_predict(data)

    agglomerative = AgglomerativeClustering(
        n_clusters=optimal_k
    )

    agglomerative_labels = agglomerative.fit_predict(data)

    return ClusteringResult(
        kmeans_labels=kmeans_labels,
        dbscan_labels=dbscan_labels,
        agglomerative_labels=agglomerative_labels,

        kmeans_score=silhouette_score(
            data,
            kmeans_labels
        ),

        dbscan_score=silhouette_score(
            data,
            dbscan_labels
        ) if len(set(dbscan_labels)) > 1 else -1,

        agglomerative_score=silhouette_score(
            data,
            agglomerative_labels
        ),

        optimal_k=optimal_k
    )


def print_results(result: ClusteringResult):

    print("\n===== A2Hunter AI =====")

    print(f"\nОптимальное K: {result.optimal_k}")

    print(f"\nKMeans:")
    print(f"Silhouette = {result.kmeans_score:.3f}")

    print(f"\nDBSCAN:")
    print(f"Silhouette = {result.dbscan_score:.3f}")

    print(f"\nAgglomerative:")
    print(f"Silhouette = {result.agglomerative_score:.3f}")


if __name__ == "__main__":
    from ai.loader import load_dataset
    from ai.preprocess import preprocess_dataset

    dataset = load_dataset()

    processed = preprocess_dataset(dataset)

    result = run_clustering(
        processed.scaled_features
    )

    print_results(result)
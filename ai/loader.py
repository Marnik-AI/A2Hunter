from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_ROOT / "data" / "kc_house_data.csv"


def load_dataset(sample_size: int = 5000) -> pd.DataFrame:
    """
    Загружает датасет недвижимости King County.

    Если объектов больше sample_size, берётся воспроизводимая
    случайная выборка, чтобы алгоритмы работали быстрее.
    """
    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Датасет не найден: {DATASET_PATH}\n"
            "Проверьте, что файл kc_house_data.csv находится в папке data."
        )

    data = pd.read_csv(DATASET_PATH)

    if sample_size > 0 and len(data) > sample_size:
        data = data.sample(n=sample_size, random_state=42)

    return data.reset_index(drop=True)


def describe_dataset(data: pd.DataFrame) -> None:
    """Выводит основную информацию о загруженном датасете."""
    print("\n=== A2Hunter AI: датасет загружен ===")
    print(f"Количество объектов: {len(data)}")
    print(f"Количество столбцов: {len(data.columns)}")
    print("\nСтолбцы:")
    print(", ".join(data.columns))
    print(f"\nКоличество пропусков: {int(data.isna().sum().sum())}")
    print(f"Количество дубликатов: {int(data.duplicated().sum())}")


if __name__ == "__main__":
    dataset = load_dataset()
    describe_dataset(dataset)
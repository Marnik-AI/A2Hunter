from dataclasses import dataclass

import pandas as pd
from sklearn.preprocessing import StandardScaler


FEATURE_COLUMNS = [
    "price",
    "bedrooms",
    "bathrooms",
    "sqft_living",
    "sqft_lot",
    "floors",
    "waterfront",
    "view",
    "condition",
    "grade",
    "sqft_above",
    "sqft_basement",
    "yr_built",
    "lat",
    "long",
]


@dataclass
class PreprocessingResult:
    cleaned_data: pd.DataFrame
    features: pd.DataFrame
    scaled_features: pd.DataFrame
    scaler: StandardScaler


def remove_outliers_iqr(
    data: pd.DataFrame,
    columns: list[str],
    multiplier: float = 1.5,
) -> pd.DataFrame:
    """
    Удаляет выраженные выбросы методом межквартильного размаха.
    Обрабатываются только выбранные непрерывные признаки.
    """
    cleaned_data = data.copy()

    for column in columns:
        q1 = cleaned_data[column].quantile(0.25)
        q3 = cleaned_data[column].quantile(0.75)
        iqr = q3 - q1

        lower_bound = q1 - multiplier * iqr
        upper_bound = q3 + multiplier * iqr

        cleaned_data = cleaned_data[
            cleaned_data[column].between(lower_bound, upper_bound)
        ]

    return cleaned_data.reset_index(drop=True)


def preprocess_dataset(data: pd.DataFrame) -> PreprocessingResult:
    """
    Выполняет очистку данных, выбор признаков и стандартизацию.
    """
    missing_columns = [
        column for column in FEATURE_COLUMNS if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            "В датасете отсутствуют необходимые столбцы: "
            + ", ".join(missing_columns)
        )

    cleaned_data = data.drop_duplicates().dropna(subset=FEATURE_COLUMNS).copy()

    cleaned_data = remove_outliers_iqr(
        cleaned_data,
        columns=[
            "price",
            "bedrooms",
            "bathrooms",
            "sqft_living",
            "sqft_lot",
        ],
    )

    features = cleaned_data[FEATURE_COLUMNS].copy()

    scaler = StandardScaler()
    scaled_array = scaler.fit_transform(features)

    scaled_features = pd.DataFrame(
        scaled_array,
        columns=FEATURE_COLUMNS,
        index=features.index,
    )

    return PreprocessingResult(
        cleaned_data=cleaned_data,
        features=features,
        scaled_features=scaled_features,
        scaler=scaler,
    )


def describe_preprocessing(
    original_data: pd.DataFrame,
    result: PreprocessingResult,
) -> None:
    """Выводит результат предобработки данных."""
    print("\n=== A2Hunter AI: предобработка ===")
    print(f"Объектов до очистки: {len(original_data)}")
    print(f"Объектов после очистки: {len(result.cleaned_data)}")
    print(
        f"Удалено объектов: "
        f"{len(original_data) - len(result.cleaned_data)}"
    )
    print(f"Использовано признаков: {len(FEATURE_COLUMNS)}")
    print("Пропусков после очистки: "
          f"{int(result.features.isna().sum().sum())}")

    print("\nСредние значения стандартизированных признаков:")
    print(result.scaled_features.mean().round(3).to_string())

    print("\nСтандартные отклонения:")
    print(result.scaled_features.std(ddof=0).round(3).to_string())


if __name__ == "__main__":
    from ai.loader import load_dataset

    dataset = load_dataset()
    preprocessing_result = preprocess_dataset(dataset)

    describe_preprocessing(
        original_data=dataset,
        result=preprocessing_result,
    )
"""Veri setini yükleme ve doğrulama için temizleme fonksiyonları."""

from pathlib import Path

import pandas as pd


EXPECTED_COLUMNS = [
    "year",
    "unemployment_total_pct",
    "unemployment_male_pct",
    "unemployment_female_pct",
    "series_comparability_note",
]
PERCENTAGE_COLUMNS = [
    "unemployment_total_pct",
    "unemployment_male_pct",
    "unemployment_female_pct",
]


def load_data(csv_path: str | Path) -> pd.DataFrame:
    """CSV dosyasını okur ve pandas DataFrame olarak döndürür."""
    path = Path(csv_path)
    if not path.is_file():
        raise FileNotFoundError(f"Veri dosyası bulunamadı: {path}")

    # read_csv, metin dosyasını tabloya dönüştüren pandas fonksiyonudur.
    return pd.read_csv(path)


def inspect_data_quality(dataframe: pd.DataFrame) -> dict:
    """Eksik değer, kopya satır, sütun ve yıl sırası durumunu raporlar."""
    missing_values = dataframe.isna().sum()
    year_values = (
        dataframe["year"].tolist()
        if "year" in dataframe.columns
        else []
    )

    return {
        "row_count": len(dataframe),
        "column_count": len(dataframe.columns),
        "missing_values": missing_values.to_dict(),
        "duplicate_row_count": int(dataframe.duplicated().sum()),
        "columns_match": list(dataframe.columns) == EXPECTED_COLUMNS,
        "year_count": len(year_values),
        "year_values": year_values,
        "years_in_order": year_values == sorted(year_values),
    }


def validate_data(dataframe: pd.DataFrame) -> list[str]:
    """Veri setini beklenen yapıya ve geçerli yüzdelik aralığa göre doğrular."""
    issues: list[str] = []

    if list(dataframe.columns) != EXPECTED_COLUMNS:
        issues.append("Sütun adları veya sütun sırası beklenen yapıyla uyumsuz.")

    if "year" in dataframe.columns:
        if not pd.api.types.is_integer_dtype(dataframe["year"]):
            issues.append("Yıl sütunu tam sayı türünde değil.")

        if not dataframe["year"].is_monotonic_increasing:
            issues.append("Yıllar artan sırada değil.")

    for column in PERCENTAGE_COLUMNS:
        if column not in dataframe.columns:
            issues.append(f"Eksik sütun: {column}")
            continue

        if not pd.api.types.is_numeric_dtype(dataframe[column]):
            issues.append(f"{column} sayısal türde değil.")
            continue

        invalid_values = dataframe[column].dropna()
        if ((invalid_values < 0) | (invalid_values > 100)).any():
            issues.append(f"{column} sütununda 0-100 aralığı dışı değer var.")

    return issues


def clean_data(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Veriyi işleme için güvenli biçime getirir; geçerli gözlemleri silmez."""
    cleaned = dataframe.copy()

    validate_columns(cleaned)

    # Yıl ve yüzde sütunları, beklenen sayısal türlere açıkça dönüştürülür.
    cleaned["year"] = pd.to_numeric(cleaned["year"], errors="raise").astype("int64")
    for column in PERCENTAGE_COLUMNS:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="raise").astype("float64")

    # Yıllar artan sıraya getirilir; kopya veya eksik gözlem otomatik silinmez.
    cleaned = cleaned.sort_values("year").reset_index(drop=True)

    issues = validate_data(cleaned)
    if issues:
        raise ValueError("Veri doğrulaması başarısız: " + " | ".join(issues))

    return cleaned


def validate_columns(dataframe: pd.DataFrame) -> None:
    """Beklenen sütunların tamamının bulunduğunu kontrol eder."""
    missing_columns = [
        column for column in EXPECTED_COLUMNS
        if column not in dataframe.columns
    ]
    if missing_columns:
        raise KeyError(
            "Beklenmeyen veya eksik sütun adları: "
            + ", ".join(missing_columns)
        )

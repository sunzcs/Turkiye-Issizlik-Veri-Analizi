"""İşsizlik analizi için Türkçe grafikler oluşturur."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

try:
    from src.data_cleaning import clean_data, load_data
except ModuleNotFoundError:
    # Komut satırından src klasörü içindeki dosya çalıştırıldığında
    # data_cleaning modülü aynı klasörde bulunur.
    from data_cleaning import clean_data, load_data


DATA_PATH = Path("data/turkiye_issizlik_oranlari_2014_2025.csv")
FIGURE_DIRECTORY = Path("reports/figures")


def set_turkish_style() -> None:
    """Grafiklerde tutarlı, okunabilir bir görünüm ayarlar."""
    sns.set_theme(style="whitegrid")
    plt.rcParams["font.family"] = "DejaVu Sans"
    plt.rcParams["axes.unicode_minus"] = False


def add_methodology_break(axis: plt.Axes) -> None:
    """2021 öncesi/sonrası ayrımını grafiğe ekler."""
    axis.axvline(
        x=2021,
        color="#7A1F1F",
        linestyle="--",
        linewidth=1.8,
        alpha=0.9,
    )
    axis.text(
        2021.08,
        0.97,
        "2021 yöntem değişikliği",
        transform=axis.get_xaxis_transform(),
        color="#7A1F1F",
        fontsize=9,
        va="top",
    )


def create_overall_trend(dataframe: pd.DataFrame) -> Path:
    """Genel işsizlik eğilimini çizgi grafik olarak kaydeder."""
    fig, axis = plt.subplots(figsize=(11, 6))
    axis.plot(
        dataframe["year"],
        dataframe["unemployment_total_pct"],
        marker="o",
        linewidth=2.5,
        color="#1F4E78",
        label="Genel işsizlik",
    )
    add_methodology_break(axis)
    axis.set_title(
        "Yıllara Göre Türkiye İşsizlik Oranı",
        loc="left",
        fontsize=16,
        pad=16,
    )
    axis.set_xlabel("Yıl")
    axis.set_ylabel("İşsizlik Oranı (%)")
    axis.set_xticks(dataframe["year"])
    axis.legend(title="Gösterge", loc="upper right")
    axis.text(
        0,
        -0.17,
        "Not: 2021 yılı itibarıyla TÜİK işgücü anketi tanım, kapsam ve tasarımında değişiklik yapmıştır.",
        transform=axis.transAxes,
        fontsize=9,
        color="#555555",
    )
    fig.tight_layout(rect=(0, 0.04, 1, 1))

    output_path = FIGURE_DIRECTORY / "01_yillara_gore_genel_issizlik.png"
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return output_path


def create_gender_comparison(dataframe: pd.DataFrame) -> Path:
    """Kadın ve erkek işsizlik oranlarını karşılaştırır."""
    fig, axis = plt.subplots(figsize=(11, 6))
    axis.plot(
        dataframe["year"],
        dataframe["unemployment_female_pct"],
        marker="o",
        linewidth=2.5,
        color="#C23B22",
        label="Kadın",
    )
    axis.plot(
        dataframe["year"],
        dataframe["unemployment_male_pct"],
        marker="o",
        linewidth=2.5,
        color="#2878B5",
        label="Erkek",
    )
    add_methodology_break(axis)
    axis.set_title(
        "Kadın ve Erkek İşsizlik Oranlarının Karşılaştırılması",
        loc="left",
        fontsize=16,
        pad=16,
    )
    axis.set_xlabel("Yıl")
    axis.set_ylabel("İşsizlik Oranı (%)")
    axis.set_xticks(dataframe["year"])
    axis.legend(title="Cinsiyet", loc="upper right")
    axis.text(
        0,
        -0.17,
        "Not: 2021 öncesi ve sonrası veriler aynı yöntemle doğrudan karşılaştırılmamalıdır.",
        transform=axis.transAxes,
        fontsize=9,
        color="#555555",
    )
    fig.tight_layout(rect=(0, 0.04, 1, 1))

    output_path = FIGURE_DIRECTORY / "02_kadin_erkek_issizlik_karsilastirmasi.png"
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return output_path


def create_gender_gap(dataframe: pd.DataFrame) -> Path:
    """Kadın işsizlik oranı ile erkek oranı arasındaki farkı çizelge haline getirir."""
    gap = dataframe["unemployment_female_pct"] - dataframe["unemployment_male_pct"]

    fig, axis = plt.subplots(figsize=(11, 6))
    bars = axis.bar(
        dataframe["year"],
        gap,
        color="#7A68A6",
        width=0.68,
        label="Kadın - Erkek",
    )
    axis.axhline(y=0, color="#333333", linewidth=1)
    axis.axvline(
        x=2020.5,
        color="#7A1F1F",
        linestyle="--",
        linewidth=1.8,
        alpha=0.9,
    )
    axis.text(
        2020.58,
        0.97,
        "2021 yöntem değişikliği",
        transform=axis.get_xaxis_transform(),
        color="#7A1F1F",
        fontsize=9,
        va="top",
    )
    axis.bar_label(bars, fmt="%.1f", padding=3, fontsize=9)
    axis.set_title(
        "Kadın ve Erkek İşsizlik Oranı Arasındaki Fark",
        loc="left",
        fontsize=16,
        pad=16,
    )
    axis.set_xlabel("Yıl")
    axis.set_ylabel("İşsizlik Farkı (Yüzde Puan)")
    axis.set_xticks(dataframe["year"])
    axis.legend(title="Fark", loc="upper left")
    axis.text(
        0,
        -0.17,
        "Not: Pozitif değerler kadın işsizlik oranının erkek oranından yüksek olduğunu gösterir.",
        transform=axis.transAxes,
        fontsize=9,
        color="#555555",
    )
    fig.tight_layout(rect=(0, 0.04, 1, 1))

    output_path = FIGURE_DIRECTORY / "03_kadin_erkek_issizlik_farki.png"
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return output_path


def main() -> None:
    """Tüm üç grafiği oluşturur."""
    set_turkish_style()
    FIGURE_DIRECTORY.mkdir(parents=True, exist_ok=True)
    dataframe = clean_data(load_data(DATA_PATH))

    output_paths = [
        create_overall_trend(dataframe),
        create_gender_comparison(dataframe),
        create_gender_gap(dataframe),
    ]
    for output_path in output_paths:
        print(output_path)


if __name__ == "__main__":
    main()

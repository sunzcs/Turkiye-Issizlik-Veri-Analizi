from pathlib import Path

import pandas as pd
import streamlit as st

from src.data_cleaning import clean_data, load_data


PROJECT_ROOT = Path(__file__).resolve().parent
DATA_PATH = PROJECT_ROOT / "data" / "turkiye_issizlik_oranlari_2014_2025.csv"
RATE_COLUMNS = {
    "unemployment_total_pct": "Genel",
    "unemployment_male_pct": "Erkek",
    "unemployment_female_pct": "Kadın",
}


@st.cache_data(show_spinner=False)
def load_dashboard_data() -> pd.DataFrame:
    """Load and prepare the validated unemployment series."""
    data = clean_data(load_data(DATA_PATH))
    data["gender_gap"] = (
        data["unemployment_female_pct"] - data["unemployment_male_pct"]
    )
    data["period"] = data["year"].map(
        lambda year: "2014-2020" if year <= 2020 else "2021-2025"
    )
    return data


def format_delta(current: float, previous: float | None) -> str | None:
    if previous is None:
        return None
    change = current - previous
    return f"{change:+.1f} yüzde puan"


st.set_page_config(
    page_title="Türkiye'de İşsizlik Analizi",
    page_icon="📈",
    layout="wide",
)

st.title("Türkiye'de İşsizlik Analizi")
st.markdown(
    "2014-2025 döneminde genel, kadın ve erkek işsizlik oranlarını "
    "keşfedin ve yıllara göre karşılaştırın."
)

if not DATA_PATH.is_file():
    st.error(f"Veri dosyası bulunamadı: {DATA_PATH}")
    st.stop()

data = load_dashboard_data()
year_range = st.sidebar.slider(
    "Yıl aralığı",
    min_value=int(data["year"].min()),
    max_value=int(data["year"].max()),
    value=(int(data["year"].min()), int(data["year"].max())),
    step=1,
)

filtered_data = data.loc[data["year"].between(*year_range)].copy()
latest = filtered_data.iloc[-1]
previous = filtered_data.iloc[-2] if len(filtered_data) > 1 else None

st.sidebar.caption(f"Gösterilen dönem: {year_range[0]}-{year_range[1]}")
st.caption(
    f"Son gösterilen yıl: {int(latest['year'])} · "
    "Oranlar yüzde, cinsiyet farkı yüzde puan olarak verilmiştir."
)

total_col, female_col, male_col, gap_col = st.columns(4)
total_col.metric(
    "Genel işsizlik",
    f"{latest['unemployment_total_pct']:.1f}%",
    delta=format_delta(
        latest["unemployment_total_pct"],
        previous["unemployment_total_pct"] if previous is not None else None,
    ),
    delta_color="inverse",
)
female_col.metric(
    "Kadın işsizliği",
    f"{latest['unemployment_female_pct']:.1f}%",
    delta=format_delta(
        latest["unemployment_female_pct"],
        previous["unemployment_female_pct"] if previous is not None else None,
    ),
    delta_color="inverse",
)
male_col.metric(
    "Erkek işsizliği",
    f"{latest['unemployment_male_pct']:.1f}%",
    delta=format_delta(
        latest["unemployment_male_pct"],
        previous["unemployment_male_pct"] if previous is not None else None,
    ),
    delta_color="inverse",
)
gap_col.metric(
    "Kadın-Erkek farkı",
    f"{latest['gender_gap']:.1f} yüzde puan",
    delta=format_delta(
        latest["gender_gap"],
        previous["gender_gap"] if previous is not None else None,
    ),
    delta_color="off",
)

st.info(
    "TÜİK, 2021'de işgücü istatistiklerinin tanım, kapsam ve anket tasarımını "
    "değiştirmiştir. Bu nedenle 2021 öncesi ve sonrası oranlar doğrudan "
    "karşılaştırılırken yöntem değişikliği dikkate alınmalıdır."
)

st.subheader("Yıllara göre işsizlik oranları")
trend_data = (
    filtered_data.set_index("year")
    .rename(columns=RATE_COLUMNS)[["Genel", "Kadın", "Erkek"]]
)
st.line_chart(trend_data, height=360)

st.subheader("Kadın-Erkek işsizlik farkı")
gap_data = filtered_data.set_index("year")[["gender_gap"]].rename(
    columns={"gender_gap": "Fark (yüzde puan)"}
)
st.bar_chart(gap_data, height=360)

st.subheader("Dönemlere göre ortalama oranlar")
period_averages = (
    filtered_data.groupby("period", sort=False)[list(RATE_COLUMNS)]
    .mean()
    .rename(columns=RATE_COLUMNS)
    .round(2)
)
st.dataframe(period_averages, width="stretch")

with st.expander("Filtrelenen verileri göster"):
    table_data = filtered_data[
        [
            "year",
            "unemployment_total_pct",
            "unemployment_female_pct",
            "unemployment_male_pct",
            "gender_gap",
        ]
    ].rename(
        columns={
            "year": "Yıl",
            **RATE_COLUMNS,
            "gender_gap": "Kadın-Erkek farkı (yüzde puan)",
        }
    )
    st.dataframe(
        table_data.style.format(
            {
                "Genel": "{:.1f}%",
                "Kadın": "{:.1f}%",
                "Erkek": "{:.1f}%",
                "Kadın-Erkek farkı (yüzde puan)": "{:.1f}",
            }
        ),
        width="stretch",
        hide_index=True,
    )

st.caption(
    "Kaynak: TÜİK, İstatistiklerle Kadın 2025, Tablo 6.1 · "
    "https://data.tuik.gov.tr/"
)

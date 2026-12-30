from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Beijing Air Quality Dashboard (2013–2017)",
    page_icon="🌫️",
    layout="wide",
)

sns.set_theme(style="whitegrid")
plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False

AQI_ORDER = [
    "Good (0–12)",
    "Moderate (12.1–35.4)",
    "USG (35.5–55.4)",
    "Unhealthy (55.5–150.4)",
    "Very Unhealthy (150.5–250.4)",
    "Hazardous (>250.4)",
]

WIND_ORDER = [
    "0–1 m/s (Tenang)",
    "1–2 m/s (Lemah)",
    "2–3 m/s (Sedang)",
    "3–4 m/s (Cukup Kencang)",
    ">4 m/s (Kencang)",
]


@st.cache_data
def load_data() -> pd.DataFrame:
    data_path = Path(__file__).resolve().parent / "main_data.csv"
    df = pd.read_csv(data_path)
    df["date"] = pd.to_datetime(df["date"])
    return df


def pm25_status_label(value: float) -> str:
    if value <= 12.0:
        return "Good"
    if value <= 35.4:
        return "Moderate"
    if value <= 55.4:
        return "Unhealthy for Sensitive Groups"
    if value <= 150.4:
        return "Unhealthy"
    if value <= 250.4:
        return "Very Unhealthy"
    return "Hazardous"


df = load_data()

# ==================== SIDEBAR ====================
with st.sidebar:
    st.title("🌫️ Air Quality Filter")
    st.caption("Dataset: Beijing Multi-Site Air Quality (2013–2017)")

    min_date = df["date"].min().date()
    max_date = df["date"].max().date()

    date_range = st.date_input(
        "Rentang Tanggal",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date, end_date = min_date, max_date

    all_stations = sorted(df["station"].unique().tolist())
    all_seasons = ["Spring", "Summer", "Autumn", "Winter"]

    if "selected_stations" not in st.session_state:
        st.session_state["selected_stations"] = all_stations.copy()
    if "selected_seasons" not in st.session_state:
        st.session_state["selected_seasons"] = all_seasons.copy()

    st.markdown("**Pilih Stasiun Pemantauan**")
    st.caption("Klik untuk mengaktifkan / menonaktifkan (pilihan tetap terlihat).")
    btn_s1, btn_s2 = st.columns(2)
    with btn_s1:
        if st.button("Semua Stasiun", use_container_width=True):
            st.session_state["selected_stations"] = all_stations.copy()
    with btn_s2:
        if st.button("Hapus Semua", use_container_width=True):
            st.session_state["selected_stations"] = []

    selected_stations = st.pills(
        "Pilih Stasiun Pemantauan",
        options=all_stations,
        selection_mode="multi",
        key="selected_stations",
        label_visibility="collapsed",
    )

    st.markdown("**Pilih Musim**")
    selected_seasons = st.pills(
        "Pilih Musim",
        options=all_seasons,
        selection_mode="multi",
        key="selected_seasons",
        label_visibility="collapsed",
    )

# Filter dataframe
filtered_df = df[
    (df["date"].dt.date >= start_date)
    & (df["date"].dt.date <= end_date)
    & (df["station"].isin(selected_stations))
    & (df["season"].isin(selected_seasons))
].copy()

# ==================== HEADER ====================
st.title("Beijing Air Quality Analysis Dashboard (2013–2017)")
st.markdown(
    "Dashboard interaktif untuk menganalisis **distribusi spasial & musiman PM2.5**, "
    "**pengaruh faktor meteorologi (kecepatan angin)**, serta **klasterisasi kategori kualitas udara (US EPA)** "
    "di 12 stasiun pemantauan Beijing."
)

if filtered_df.empty:
    st.warning("Tidak ada data untuk kombinasi filter yang dipilih. Silakan perluas filter pada sidebar.")
    st.stop()

# ==================== KPI METRICS ====================
mean_pm25 = filtered_df["PM2.5"].mean()
median_pm25 = filtered_df["PM2.5"].median()
unhealthy_pct = (filtered_df["PM2.5"] > 55.4).mean() * 100
mean_wind = filtered_df["WSPM"].mean()

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Rata-rata PM2.5", f"{mean_pm25:.1f} µg/m³", pm25_status_label(mean_pm25), delta_color="off")
with col2:
    st.metric("Median PM2.5", f"{median_pm25:.1f} µg/m³")
with col3:
    st.metric("Hari Tidak Sehat (>55,4 µg/m³)", f"{unhealthy_pct:.1f}%")
with col4:
    st.metric("Rata-rata Kecepatan Angin", f"{mean_wind:.2f} m/s")

st.divider()

# ==================== TABS ====================
tab1, tab2, tab3 = st.tabs([
    "📊 Stasiun & Pola Musiman",
    "🌬️ Meteorologi & Kecepatan Angin",
    "🗺️ Analisis Lanjutan (AQI & Geospasial)",
])

# -------------------- TAB 1 --------------------
with tab1:
    st.subheader("Perbandingan PM2.5 Antarstasiun & Tren Bulanan")
    c1, c2 = st.columns([1.05, 1.15])

    with c1:
        station_mean = filtered_df.groupby("station")["PM2.5"].mean().sort_values(ascending=True)
        overall_mean = filtered_df["PM2.5"].mean()
        top_n = set(station_mean.tail(min(3, len(station_mean))).index)
        bot_n = set(station_mean.head(min(3, len(station_mean))).index) - top_n

        colors = [
            "#C0392B" if s in top_n else ("#1F77B4" if s in bot_n else "#B0BEC5")
            for s in station_mean.index
        ]

        fig, ax = plt.subplots(figsize=(7.5, 5.2))
        bars = ax.barh(station_mean.index, station_mean.values, color=colors, height=0.65)
        ax.axvline(overall_mean, color="#2C3E50", linestyle="--", linewidth=1.2, label=f"Rata-rata ({overall_mean:.1f})")
        ax.axvline(35.4, color="#27AE60", linestyle=":", linewidth=1.4, label="Batas Moderate EPA (35,4)")

        for bar in bars:
            val = bar.get_width()
            ax.text(val + 1.0, bar.get_y() + bar.get_height() / 2, f"{val:.1f}", va="center", fontsize=9, fontweight="bold")

        ax.set_xlim(0, max(105, station_mean.max() * 1.15))
        ax.set_xlabel("Rata-rata PM2.5 (µg/m³)")
        ax.set_title("Rata-rata PM2.5 per Stasiun", fontweight="bold", loc="left")
        ax.legend(loc="lower right", fontsize=8.5)
        ax.grid(axis="x", linestyle="--", alpha=0.4)
        ax.grid(axis="y", visible=False)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    with c2:
        monthly_trend = (
            filtered_df.assign(year_month=filtered_df["date"].dt.to_period("M").dt.to_timestamp())
            .groupby("year_month", as_index=False)["PM2.5"]
            .mean()
        )
        fig, ax = plt.subplots(figsize=(8, 5.2))
        ax.plot(monthly_trend["year_month"], monthly_trend["PM2.5"], color="#2C3E50", linewidth=2.2, marker="o", markersize=4)
        ax.axhline(35.4, color="#27AE60", linestyle=":", linewidth=1.3, label="Batas Moderate EPA (35,4 µg/m³)")
        ax.fill_between(monthly_trend["year_month"], monthly_trend["PM2.5"], alpha=0.12, color="#C0392B")
        ax.set_ylabel("Rata-rata PM2.5 (µg/m³)")
        ax.set_xlabel("Periode (Bulan)")
        ax.set_title("Tren Bulanan Konsentrasi PM2.5", fontweight="bold", loc="left")
        ax.legend(loc="upper right", fontsize=8.5)
        ax.grid(True, linestyle="--", alpha=0.4)
        plt.xticks(rotation=30)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    # Rata-rata per bulan kalender (1-12)
    month_names = {
        1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "Mei", 6: "Jun",
        7: "Jul", 8: "Agu", 9: "Sep", 10: "Okt", 11: "Nov", 12: "Des",
    }
    cal_month = filtered_df.groupby("month")["PM2.5"].mean()
    fig, ax = plt.subplots(figsize=(12, 3.8))
    labels = [month_names[m] for m in cal_month.index]
    m_colors = ["#C0392B" if v == cal_month.max() else ("#1F77B4" if v == cal_month.min() else "#95A5A6") for v in cal_month.values]
    bars = ax.bar(labels, cal_month.values, color=m_colors, width=0.6)
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5, f"{bar.get_height():.1f}", ha="center", va="bottom", fontsize=9, fontweight="bold")
    ax.set_ylim(0, max(115, cal_month.max() * 1.18))
    ax.set_ylabel("Rata-rata PM2.5 (µg/m³)")
    ax.set_title("Pola Musiman PM2.5 Berdasarkan Bulan Kalender", fontweight="bold", loc="left")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.grid(axis="x", visible=False)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

# -------------------- TAB 2 --------------------
with tab2:
    st.subheader("Korelasi Faktor Meteorologi & Dampak Kecepatan Angin terhadap PM2.5")
    c1, c2 = st.columns(2)

    with c1:
        corr_cols = ["PM10", "CO", "NO2", "SO2", "DEWP", "PRES", "RAIN", "TEMP", "O3", "WSPM"]
        corr_vals = filtered_df[corr_cols].corrwith(filtered_df["PM2.5"]).dropna().sort_values()
        bar_c = ["#1F77B4" if v < 0 else "#C0392B" for v in corr_vals.values]

        fig, ax = plt.subplots(figsize=(7.2, 5.0))
        bars = ax.barh(corr_vals.index, corr_vals.values, color=bar_c, height=0.62)
        ax.axvline(0, color="#2C3E50", linewidth=1.0)
        for bar in bars:
            val = bar.get_width()
            offset = 0.02 if val >= 0 else -0.02
            ha = "left" if val >= 0 else "right"
            ax.text(val + offset, bar.get_y() + bar.get_height() / 2, f"{val:+.2f}", va="center", ha=ha, fontsize=9, fontweight="bold")
        ax.set_xlim(-0.5, 1.08)
        ax.set_xlabel("Koefisien Korelasi Pearson (r)")
        ax.set_title("Korelasi Variabel terhadap PM2.5", fontweight="bold", loc="left")
        ax.grid(axis="x", linestyle="--", alpha=0.4)
        ax.grid(axis="y", visible=False)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    with c2:
        wind_agg = (
            filtered_df.groupby("wind_category")["PM2.5"]
            .agg(["mean", "median"])
            .reindex(WIND_ORDER)
            .dropna()
        )
        fig, ax = plt.subplots(figsize=(7.5, 5.0))
        x = np.arange(len(wind_agg))
        w = 0.36
        b1 = ax.bar(x - w / 2, wind_agg["mean"], width=w, color="#C0392B", label="Rata-rata (Mean)")
        b2 = ax.bar(x + w / 2, wind_agg["median"], width=w, color="#34495E", label="Median")
        for bar in b1:
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5, f"{bar.get_height():.0f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#C0392B")
        for bar in b2:
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5, f"{bar.get_height():.0f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#34495E")

        ax.set_xticks(x)
        ax.set_xticklabels([lbl.replace(" ", "\n", 1) for lbl in wind_agg.index], fontsize=8.5)
        ax.set_ylim(0, max(125, wind_agg["mean"].max() * 1.18))
        ax.set_ylabel("Konsentrasi PM2.5 (µg/m³)")
        ax.set_title("Dispersi PM2.5 Berdasarkan Kecepatan Angin (WSPM)", fontweight="bold", loc="left")
        ax.legend()
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        ax.grid(axis="x", visible=False)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

# -------------------- TAB 3 --------------------
with tab3:
    st.subheader("Clustering Kategori Kualitas Udara (US EPA) & Analisis Geospasial")
    c1, c2 = st.columns([1.0, 1.15])

    with c1:
        aqi_counts = (
            filtered_df["aqi_category"]
            .value_counts(normalize=True)
            .reindex(AQI_ORDER, fill_value=0)
            * 100
        )
        aqi_colors = ["#2ECC71", "#F1C40F", "#E67E22", "#E74C3C", "#8E44AD", "#641E16"]

        fig, ax = plt.subplots(figsize=(7.2, 5.0))
        bars = ax.barh(aqi_counts.index[::-1], aqi_counts.values[::-1], color=aqi_colors[::-1], height=0.6)
        for bar in bars:
            val = bar.get_width()
            ax.text(val + 0.6, bar.get_y() + bar.get_height() / 2, f"{val:.1f}%", va="center", fontsize=9, fontweight="bold")
        ax.set_xlim(0, max(45, aqi_counts.max() * 1.2))
        ax.set_xlabel("Persentase Hari (%)")
        ax.set_title("Distribusi Kategori Kualitas Udara (US EPA PM2.5)", fontweight="bold", loc="left")
        ax.grid(axis="x", linestyle="--", alpha=0.4)
        ax.grid(axis="y", visible=False)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    with c2:
        geo_df = (
            filtered_df.groupby(["station", "lat", "lon", "area_type"], as_index=False)
            .agg(
                mean_pm25=("PM2.5", "mean"),
                unhealthy_pct=("PM2.5", lambda s: (s > 55.4).mean() * 100),
            )
            .sort_values("mean_pm25", ascending=False)
        )

        fig, ax = plt.subplots(figsize=(7.8, 5.0))
        sc = ax.scatter(
            geo_df["lon"],
            geo_df["lat"],
            c=geo_df["mean_pm25"],
            s=np.clip((geo_df["mean_pm25"] - 35) * 14, 80, 900),
            cmap="YlOrRd",
            edgecolors="#2C3E50",
            linewidth=1.1,
            alpha=0.92,
            zorder=3,
        )
        for _, row in geo_df.iterrows():
            ax.annotate(
                f"{row['station']} ({row['mean_pm25']:.1f})",
                xy=(row["lon"], row["lat"]),
                xytext=(5, 4),
                textcoords="offset points",
                fontsize=8,
                fontweight="bold",
                color="#1B2631",
            )
        cbar = plt.colorbar(sc, ax=ax, pad=0.02)
        cbar.set_label("Rata-rata PM2.5 (µg/m³)")
        ax.set_xlim(116.12, 116.75)
        ax.set_ylim(39.84, 40.37)
        ax.set_xlabel("Longitude (°E)")
        ax.set_ylabel("Latitude (°N)")
        ax.set_title("Peta Geospasial Rata-rata PM2.5 di 12 Stasiun Beijing", fontweight="bold", loc="left")
        ax.grid(True, linestyle="--", alpha=0.4)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    st.markdown("#### Ringkasan Spasial per Stasiun")
    display_geo = geo_df.rename(columns={
        "station": "Stasiun",
        "area_type": "Tipe Wilayah",
        "lat": "Latitude",
        "lon": "Longitude",
        "mean_pm25": "Rata-rata PM2.5 (µg/m³)",
        "unhealthy_pct": "Hari Unhealthy+ (%)",
    })
    st.dataframe(
        display_geo.style.format({
            "Latitude": "{:.3f}",
            "Longitude": "{:.3f}",
            "Rata-rata PM2.5 (µg/m³)": "{:.2f}",
            "Hari Unhealthy+ (%)": "{:.1f}%",
        }),
        use_container_width=True,
        hide_index=True,
    )

st.caption("Sumber Data: Beijing Multi-Site Air-Quality Data Set (Maret 2013 – Februari 2017) | Dicoding Submission")

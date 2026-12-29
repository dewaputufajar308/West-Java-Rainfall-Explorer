
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import json
import os

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Jelajah Curah Hujan Jawa Barat",
    page_icon="🌧️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>
    .stApp {
        background-color: #F5F7FA;
        color: #1E293B;
    }

    [data-testid="stAppViewContainer"] {
        background-color: #F5F7FA;
    }

    [data-testid="stHeader"] {
        background-color: #F5F7FA;
    }

    [data-testid="stSidebar"] {
        background-color: #142B45;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    [data-testid="stMain"] {
        color: #1E293B;
    }

    [data-testid="stMain"] h1,
    [data-testid="stMain"] h2,
    [data-testid="stMain"] h3,
    [data-testid="stMain"] p,
    [data-testid="stMain"] label,
    [data-testid="stMain"] span {
        color: #1E293B;
    }

    .main-header {
        font-size: 30px;
        font-weight: 750;
        color: #142B45 !important;
        margin-bottom: 2px;
    }

    .sub-header {
        font-size: 14px;
        color: #64748B !important;
        margin-bottom: 24px;
    }

    .section-header {
        font-size: 20px;
        font-weight: 650;
        color: #142B45 !important;
        margin-top: 18px;
        margin-bottom: 12px;
    }

    div[data-testid="stMetric"] {
        background: #FFFFFF;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
    }

    div[data-testid="stMetric"] label,
    div[data-testid="stMetric"] [data-testid="stMetricValue"],
    div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
        color: #1E293B !important;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
    }

    [data-testid="stAlert"] {
        color: #1E293B;
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# PROJECT PATHS
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

RAINFALL_FILE = os.path.join(
    DATA_DIR,
    "west_java_rainfall_corrected_2021_2025.csv"
)

METADATA_FILE = os.path.join(
    DATA_DIR,
    "west_java_station_metadata.csv"
)

BOUNDARY_FILE = os.path.join(
    DATA_DIR,
    "west_java_boundary.geojson"
)

# =========================================================
# LOAD DATA
# =========================================================

@st.cache_data
def load_data():
    rainfall = pd.read_csv(RAINFALL_FILE)
    metadata = pd.read_csv(METADATA_FILE)

    with open(BOUNDARY_FILE, "r", encoding="utf-8") as file:
        boundary = json.load(file)

    rainfall["date"] = pd.to_datetime(
        dict(
            year=rainfall["year"],
            month=rainfall["month"],
            day=1
        )
    )

    return rainfall, metadata, boundary


if not os.path.exists(RAINFALL_FILE):
    st.error("Rainfall dataset not found.")
    st.stop()

if not os.path.exists(METADATA_FILE):
    st.error("Station metadata not found.")
    st.stop()

if not os.path.exists(BOUNDARY_FILE):
    st.error("West Java boundary file not found.")
    st.stop()

df, station_metadata, geojson = load_data()

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown("# 🌧️ Curah Hujan Jabar")
st.sidebar.caption("JELAJAH DATA JAWA BARAT")
st.sidebar.markdown("---")

pages = {
    "Ringkasan": "01",
    "Perbandingan Wilayah": "02",
    "Tren Curah Hujan": "03",
    "Hubungan Elevasi": "04",
    "Detail Stasiun": "05"
}

selected_page = st.sidebar.radio(
    "NAVIGASI",
    list(pages.keys())
)

st.sidebar.markdown("---")
st.sidebar.caption("INFORMASI DATA")
st.sidebar.write("📍 Jawa Barat, Indonesia")
st.sidebar.write("📅 2021 – 2025")
st.sidebar.write("🌧️ Curah hujan bulanan")
st.sidebar.markdown("---")
st.sidebar.caption("Sumber: SACA&D")

# =========================================================
# GLOBAL HEADER
# =========================================================

st.markdown(
    '<div class="main-header">Jelajah Curah Hujan Jawa Barat</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-header">'
    'Analisis Historis Curah Hujan | Jawa Barat, Indonesia | 2021–2025'
    '</div>',
    unsafe_allow_html=True
)

# =========================================================
# PAGE 1: OVERVIEW
# =========================================================

if selected_page == "Ringkasan":

    st.markdown("## Ringkasan Curah Hujan Wilayah")
    st.write(
        "Jelajahi data historis curah hujan di berbagai "
        "kabupaten dan kota di Jawa Barat."
    )

    # -----------------------------------------------------
    # DATA PREPARATION
    # -----------------------------------------------------

    valid = df.dropna(subset=["rainfall_mm"]).copy()

    station_average = (
        valid.groupby(["district", "station_id"], as_index=False)
        ["rainfall_mm"].mean()
    )

    regional_average = (
        station_average.groupby("district", as_index=False)
        .agg(
            average_rainfall_mm=("rainfall_mm", "mean"),
            station_count=("station_id", "nunique")
        )
    )

    completeness = len(valid) / len(df) * 100

    # -----------------------------------------------------
    # KPI CARDS
    # -----------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Stasiun Pengamatan",
        f"{df['station_id'].nunique():,}"
    )

    col2.metric(
        "Kabupaten / Kota",
        f"{df['district'].nunique():,}"
    )

    col3.metric(
        "Data Bulanan Valid",
        f"{len(valid):,}"
    )

    col4.metric(
        "Kelengkapan Data",
        f"{completeness:.1f}%"
    )

    st.markdown("---")

    # -----------------------------------------------------
    # MAP AND REGIONAL RANKING
    # -----------------------------------------------------

    map_col, ranking_col = st.columns([1.65, 1])

    with map_col:

        st.markdown("### Sebaran Curah Hujan per Wilayah")

        # Join regional statistics to GeoJSON features
        map_data = regional_average.set_index("district")

        map_geojson = json.loads(json.dumps(geojson))

        for feature in map_geojson["features"]:
            district_name = feature["properties"].get("wadmkk")

            if district_name in map_data.index:
                row = map_data.loc[district_name]

                feature["properties"]["average_rainfall_mm"] = (
                    float(row["average_rainfall_mm"])
                )

                feature["properties"]["station_count"] = (
                    int(row["station_count"])
                )
            else:
                feature["properties"]["average_rainfall_mm"] = None
                feature["properties"]["station_count"] = 0

        fig_map = px.choropleth_mapbox(
            regional_average,
            geojson=map_geojson,
            locations="district",
            featureidkey="properties.wadmkk",
            color="average_rainfall_mm",
            color_continuous_scale="Blues",
            mapbox_style="carto-positron",
            zoom=6.7,
            center={"lat": -6.85, "lon": 107.6},
            opacity=0.75,
            hover_name="district",
            hover_data={
                "average_rainfall_mm": ":.1f",
                "station_count": True,
                "district": False
            },
            labels={
                "average_rainfall_mm": "Rata-rata Curah Hujan (mm)",
                "station_count": "Stasiun Pengamatan"
            }
        )

        # Display administrative boundaries, including regions without data
        fig_map.update_traces(
            marker_line_width=1,
            marker_line_color="white"
        )

        fig_map.update_layout(
            template="plotly_white",
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF",
            height=570,
            margin=dict(l=0, r=0, t=10, b=0),
            coloraxis_colorbar=dict(
                title=dict(
                    text="Curah Hujan (mm)",
                    font=dict(color="#142B45", size=13)
                ),
                tickfont=dict(color="#475569", size=11),
                outlinewidth=0
            ),
            font=dict(
                family="Arial",
                color="#142B45",
                size=12
            )
        )

        fig_map.update_layout(
            font_color="#142B45",
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF"
        )

        st.plotly_chart(
            fig_map,
            use_container_width=True
        )

        st.caption(
            "Rata-rata wilayah dihitung dengan terlebih dahulu menghitung "
            "rata-rata observasi bulanan valid pada setiap stasiun, kemudian "
            "merata-ratakannya antarstasiun. Wilayah tanpa stasiun terpilih tidak memiliki data."
        )

    with ranking_col:

        st.markdown("### 10 Wilayah dengan Curah Hujan Tertinggi")

        ranking = regional_average.sort_values(
            "average_rainfall_mm",
            ascending=False
        ).head(10).sort_values(
            "average_rainfall_mm",
            ascending=True
        )

        fig_rank = px.bar(
            ranking,
            x="average_rainfall_mm",
            y="district",
            orientation="h",
            text="average_rainfall_mm",
            color="average_rainfall_mm",
            color_continuous_scale="Blues",
            labels={
                "average_rainfall_mm": "Rata-rata Curah Hujan (mm)",
                "district": "Kabupaten/Kota"
            }
        )

        fig_rank.update_traces(
            texttemplate="%{text:.1f}",
            textposition="outside",
            cliponaxis=False
        )

        fig_rank.update_layout(
            template="plotly_white",
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF",
            height=570,
            showlegend=False,
            coloraxis_showscale=False,
            margin=dict(l=0, r=35, t=10, b=35),
            yaxis_title=None,
            xaxis_title="Rata-rata Curah Hujan (mm)",
            font=dict(
                family="Arial",
                color="#142B45",
                size=12
            ),
            xaxis=dict(
                title_font=dict(color="#142B45", size=13),
                tickfont=dict(color="#475569", size=11),
                showgrid=True,
                gridcolor="#E2E8F0",
                zeroline=False
            ),
            yaxis=dict(
                tickfont=dict(color="#142B45", size=11),
                showgrid=False,
                automargin=True
            )
        )

        st.plotly_chart(
            fig_rank,
            use_container_width=True
        )

    # -----------------------------------------------------
    # DATA INTERPRETATION
    # -----------------------------------------------------

    highest = regional_average.loc[
        regional_average["average_rainfall_mm"].idxmax()
    ]

    st.markdown("### Temuan Utama")

    st.success(
        f"**{highest['district']}** memiliki rata-rata curah hujan tertinggi "
        f"di antara wilayah yang memiliki stasiun pengamatan terpilih, yaitu "
        f"**{highest['average_rainfall_mm']:.1f} mm** selama periode 2021–2025."
    )

    st.caption(
        "Catatan: Perbandingan ini bersifat eksploratif berdasarkan rata-rata stasiun, "
        "bukan estimasi curah hujan wilayah yang diperoleh melalui interpolasi spasial."
    )

# =========================================================
# PAGE 2: REGIONAL COMPARISON
# =========================================================

if selected_page == "Perbandingan Wilayah":

    st.markdown("## Perbandingan Curah Hujan Antarwilayah")

    st.write(
        "Bandingkan rata-rata curah hujan antara dua "
        "kabupaten/kota di Jawa Barat pada periode yang dipilih."
    )

    # -----------------------------------------------------
    # FILTER PERBANDINGAN
    # -----------------------------------------------------

    available_regions = sorted(
        df["district"].dropna().unique().tolist()
    )

    filter_col1, filter_col2, filter_col3 = st.columns(3)

    with filter_col1:
        region_1 = st.selectbox(
            "Pilih Wilayah Pertama",
            available_regions,
            index=0,
            key="comparison_region_1"
        )

    with filter_col2:
        region_2_options = [
            region for region in available_regions
            if region != region_1
        ]

        region_2 = st.selectbox(
            "Pilih Wilayah Kedua",
            region_2_options,
            index=0,
            key="comparison_region_2"
        )

    with filter_col3:
        selected_years = st.slider(
            "Rentang Tahun",
            min_value=2021,
            max_value=2025,
            value=(2021, 2025),
            step=1,
            key="comparison_years"
        )

    # -----------------------------------------------------
    # PERSIAPAN DATA
    # -----------------------------------------------------

    comparison_data = df[
        (df["district"].isin([region_1, region_2])) &
        (df["year"].between(
            selected_years[0],
            selected_years[1]
        ))
    ].dropna(subset=["rainfall_mm"]).copy()

    if comparison_data.empty:

        st.warning(
            "Tidak terdapat data curah hujan valid "
            "untuk pilihan wilayah dan periode tersebut."
        )

    else:

        # Hitung rata-rata setiap stasiun terlebih dahulu
        station_average = (
            comparison_data
            .groupby(
                ["district", "station_id"],
                as_index=False
            )
            .agg(
                average_rainfall_mm=("rainfall_mm", "mean"),
                valid_months=("rainfall_mm", "count")
            )
        )

        # Kemudian hitung rata-rata antarstasiun
        comparison_summary = (
            station_average
            .groupby("district", as_index=False)
            .agg(
                average_rainfall_mm=(
                    "average_rainfall_mm", "mean"
                ),
                station_count=("station_id", "nunique"),
                total_station_observations=(
                    "valid_months", "sum"
                )
            )
        )

        # Pastikan kedua wilayah tetap muncul
        comparison_summary = (
            comparison_summary
            .set_index("district")
            .reindex([region_1, region_2])
            .reset_index()
        )

        # -------------------------------------------------
        # METRIK PERBANDINGAN
        # -------------------------------------------------

        st.markdown("---")
        st.markdown("### Ringkasan Perbandingan")

        metric_col1, metric_col2, metric_col3 = st.columns(3)

        value_1 = comparison_summary.loc[
            comparison_summary["district"] == region_1,
            "average_rainfall_mm"
        ].iloc[0]

        value_2 = comparison_summary.loc[
            comparison_summary["district"] == region_2,
            "average_rainfall_mm"
        ].iloc[0]

        with metric_col1:
            st.metric(
                label=region_1,
                value=(
                    f"{value_1:.1f} mm"
                    if pd.notna(value_1) else "Tidak tersedia"
                )
            )

        with metric_col2:
            st.metric(
                label=region_2,
                value=(
                    f"{value_2:.1f} mm"
                    if pd.notna(value_2) else "Tidak tersedia"
                )
            )

        with metric_col3:
            if pd.notna(value_1) and pd.notna(value_2):
                difference = abs(value_1 - value_2)

                st.metric(
                    label="Selisih Rata-rata",
                    value=f"{difference:.1f} mm"
                )
            else:
                st.metric(
                    label="Selisih Rata-rata",
                    value="Tidak tersedia"
                )

        # -------------------------------------------------
        # GRAFIK PERBANDINGAN
        # -------------------------------------------------

        st.markdown("### Grafik Perbandingan Curah Hujan")

        chart_data = comparison_summary.dropna(
            subset=["average_rainfall_mm"]
        )

        if not chart_data.empty:

            fig_comparison = px.bar(
                chart_data,
                x="district",
                y="average_rainfall_mm",
                color="district",
                text="average_rainfall_mm",
                labels={
                    "district": "Kabupaten/Kota",
                    "average_rainfall_mm": "Rata-rata Curah Hujan (mm)"
                },
                color_discrete_sequence=[
                    "#174A7E",
                    "#78B7D0"
                ]
            )

            fig_comparison.update_traces(
                texttemplate="%{text:.1f} mm",
                textposition="outside",
                cliponaxis=False
            )

            fig_comparison.update_layout(
                template="plotly_white",
                font=dict(
                    color="#1E293B",
                    size=12
                ),
                paper_bgcolor="#FFFFFF",
                plot_bgcolor="#FFFFFF",
                height=450,
                showlegend=False,
                margin=dict(l=30, r=40, t=30, b=40),
                xaxis_title="Kabupaten/Kota",
                yaxis_title="Rata-rata Curah Hujan (mm)",
                yaxis=dict(
                    rangemode="tozero",
                    gridcolor="#E2E8F0"
                ),
                xaxis=dict(
                    tickfont=dict(color="#1E293B")
                )
            )

            st.plotly_chart(
                fig_comparison,
                use_container_width=True
            )

        # -------------------------------------------------
        # INTERPRETASI HASIL
        # -------------------------------------------------

        st.markdown("### Interpretasi Hasil")

        if pd.notna(value_1) and pd.notna(value_2):

            if value_1 > value_2:
                higher_region = region_1
                higher_value = value_1
                lower_region = region_2
                lower_value = value_2

            elif value_2 > value_1:
                higher_region = region_2
                higher_value = value_2
                lower_region = region_1
                lower_value = value_1

            else:
                higher_region = None

            if higher_region is not None:
                st.success(
                    f"Wilayah **{higher_region}** memiliki rata-rata "
                    f"curah hujan lebih tinggi, yaitu "
                    f"**{higher_value:.1f} mm**, dibandingkan "
                    f"**{lower_region}** sebesar "
                    f"**{lower_value:.1f} mm**. "
                    f"Selisih keduanya adalah "
                    f"**{abs(value_1 - value_2):.1f} mm**."
                )
            else:
                st.info(
                    "Kedua wilayah memiliki rata-rata curah hujan "
                    "yang sama pada periode yang dipilih."
                )

        else:
            st.warning(
                "Perbandingan belum dapat disimpulkan karena "
                "salah satu wilayah tidak memiliki data valid."
            )

        # -------------------------------------------------
        # INFORMASI JUMLAH STASIUN
        # -------------------------------------------------

        st.markdown("### Informasi Data Pengamatan")

        display_summary = comparison_summary.copy()

        display_summary.columns = [
            "Kabupaten/Kota",
            "Rata-rata Curah Hujan (mm)",
            "Jumlah Stasiun",
            "Jumlah Observasi Valid"
        ]

        display_summary[
            "Rata-rata Curah Hujan (mm)"
        ] = display_summary[
            "Rata-rata Curah Hujan (mm)"
        ].round(1)

        st.dataframe(
            display_summary,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Periode analisis: {selected_years[0]}–"
            f"{selected_years[1]}. Rata-rata dihitung dari "
            "observasi bulanan yang valid pada setiap stasiun, "
            "kemudian dirata-ratakan antarstasiun. "
            "Jumlah stasiun dapat berbeda antarwilayah."
        )

    # PAGE 3: RAINFALL TRENDS
# =========================================================

elif selected_page == "Tren Curah Hujan":

    st.markdown("## Tren Curah Hujan Bulanan")

    st.write(
        "Jelajahi perubahan pola curah hujan bulanan "
        "pada kabupaten atau kota di Jawa Barat."
    )

    # -----------------------------------------------------
    # FILTER WILAYAH DAN TAHUN
    # -----------------------------------------------------

    valid_data = df.dropna(
        subset=["rainfall_mm"]
    ).copy()

    available_districts = sorted(
        valid_data["district"].dropna().unique()
    )

    filter_col1, filter_col2 = st.columns([1.5, 1])

    with filter_col1:
        selected_district = st.selectbox(
            "Pilih Kabupaten/Kota",
            available_districts,
            key="trend_district"
        )

    with filter_col2:
        selected_years = st.slider(
            "Pilih Rentang Tahun",
            min_value=2021,
            max_value=2025,
            value=(2021, 2025),
            key="trend_years"
        )

    start_year, end_year = selected_years

    # -----------------------------------------------------
    # PERSIAPAN DATA
    # -----------------------------------------------------

    filtered = valid_data[
        (valid_data["district"] == selected_district) &
        (valid_data["year"].between(start_year, end_year))
    ].copy()

    # Rata-rata bulanan dihitung per stasiun terlebih dahulu
    station_monthly = (
        filtered.groupby(
            ["station_id", "month"],
            as_index=False
        )
        .agg(
            rainfall_mm=("rainfall_mm", "mean")
        )
    )

    # Kemudian dirata-ratakan antarstasiun
    monthly_summary = (
        station_monthly.groupby("month", as_index=False)
        .agg(
            average_rainfall_mm=("rainfall_mm", "mean"),
            station_count=("station_id", "nunique")
        )
    )

    month_names = {
        1: "Januari", 2: "Februari",
        3: "Maret", 4: "April",
        5: "Mei", 6: "Juni",
        7: "Juli", 8: "Agustus",
        9: "September", 10: "Oktober",
        11: "November", 12: "Desember"
    }

    monthly_summary["nama_bulan"] = (
        monthly_summary["month"].map(month_names)
    )

    # -----------------------------------------------------
    # RINGKASAN STATISTIK
    # -----------------------------------------------------

    st.markdown("---")
    st.markdown("### Ringkasan Tren Curah Hujan")

    if monthly_summary.empty:

        st.warning(
            "Tidak tersedia data curah hujan valid "
            "untuk pilihan wilayah dan periode tersebut."
        )

    else:

        highest_month = monthly_summary.loc[
            monthly_summary["average_rainfall_mm"].idxmax()
        ]

        lowest_month = monthly_summary.loc[
            monthly_summary["average_rainfall_mm"].idxmin()
        ]

        metric1, metric2, metric3 = st.columns(3)

        metric1.metric(
            "Rata-rata Curah Hujan",
            f"{monthly_summary['average_rainfall_mm'].mean():.1f} mm"
        )

        metric2.metric(
            "Bulan Tertinggi",
            highest_month["nama_bulan"],
            f"{highest_month['average_rainfall_mm']:.1f} mm"
        )

        metric3.metric(
            "Bulan Terendah",
            lowest_month["nama_bulan"],
            f"{lowest_month['average_rainfall_mm']:.1f} mm"
        )

        # -------------------------------------------------
        # GRAFIK TREN BULANAN
        # -------------------------------------------------

        st.markdown("### Grafik Tren Curah Hujan Bulanan")

        fig_trend = px.line(
            monthly_summary.sort_values("month"),
            x="nama_bulan",
            y="average_rainfall_mm",
            markers=True,
            labels={
                "nama_bulan": "Bulan",
                "average_rainfall_mm": "Rata-rata Curah Hujan (mm)"
            },
            custom_data=["station_count"]
        )

        fig_trend.update_traces(
            line=dict(color="#1769AA", width=3),
            marker=dict(size=9, color="#1769AA"),
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Rata-rata: %{y:.1f} mm<br>"
                "Jumlah stasiun: %{customdata[0]}"
                "<extra></extra>"
            )
        )

        fig_trend.update_layout(
            template="plotly_white",
            font=dict(color="#1E293B"),
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF",
            height=480,
            xaxis_title="Bulan",
            yaxis_title="Rata-rata Curah Hujan (mm)",
            margin=dict(l=20, r=20, t=30, b=20)
        )

        fig_trend.update_xaxes(
            tickfont=dict(color="#1E293B"),
            title_font=dict(color="#1E293B"),
            showgrid=False
        )

        fig_trend.update_yaxes(
            tickfont=dict(color="#1E293B"),
            title_font=dict(color="#1E293B"),
            gridcolor="#E2E8F0",
            rangemode="tozero"
        )

        st.plotly_chart(
            fig_trend,
            use_container_width=True
        )

        st.caption(
            "Setiap titik menunjukkan rata-rata curah hujan "
            "bulanan antarstasiun pada wilayah dan periode "
            "yang dipilih. Arahkan kursor ke titik untuk "
            "melihat jumlah stasiun yang berkontribusi."
        )

        # -------------------------------------------------
        # TABEL DATA BULANAN
        # -------------------------------------------------

        st.markdown("### Rincian Data Bulanan")

        display_table = monthly_summary[
            [
                "nama_bulan",
                "average_rainfall_mm",
                "station_count"
            ]
        ].copy()

        display_table.columns = [
            "Bulan",
            "Rata-rata Curah Hujan (mm)",
            "Jumlah Stasiun"
        ]

        st.dataframe(
            display_table.round(1),
            use_container_width=True,
            hide_index=True
        )

        st.info(
            f"Analisis mencakup wilayah **{selected_district}** "
            f"pada periode **{start_year}–{end_year}**. "
            "Bulan tanpa observasi valid tidak ditampilkan "
            "dan tidak dianggap memiliki curah hujan nol."
        )


# =========================================================

# =========================================================
# PAGE 4: HUBUNGAN ELEVASI DAN CURAH HUJAN
# =========================================================

elif selected_page == "Hubungan Elevasi":

    from scipy.stats import spearmanr

    st.markdown("## Hubungan Elevasi dan Curah Hujan")
    st.write(
        "Bandingkan rata-rata curah hujan pada kelompok stasiun "
        "dengan ketinggian yang berbeda di Jawa Barat."
    )

    # -----------------------------------------------------
    # FILTER RENTANG TAHUN
    # -----------------------------------------------------

    selected_years = st.slider(
        "Pilih Rentang Tahun",
        min_value=2021,
        max_value=2025,
        value=(2021, 2025),
        key="elevation_year_range"
    )

    start_year, end_year = selected_years

    # -----------------------------------------------------
    # PERSIAPAN DATA PER STASIUN
    # -----------------------------------------------------

    filtered = df[
        (df["year"] >= start_year) &
        (df["year"] <= end_year)
    ].copy()

    station_data = (
        filtered
        .dropna(subset=["rainfall_mm", "elevation_m"])
        .groupby(
            ["station_id", "station_name", "district"],
            as_index=False
        )
        .agg(
            elevation_m=("elevation_m", "first"),
            average_rainfall_mm=("rainfall_mm", "mean"),
            valid_months=("rainfall_mm", "count")
        )
    )

    station_data = station_data.dropna(
        subset=["elevation_m", "average_rainfall_mm"]
    )

    station_data = station_data[
        np.isfinite(station_data["elevation_m"]) &
        np.isfinite(station_data["average_rainfall_mm"])
    ]

    if len(station_data) < 3:
        st.warning(
            "Data stasiun belum mencukupi untuk melakukan analisis."
        )
        st.stop()

    # -----------------------------------------------------
    # KORELASI SPEARMAN
    # -----------------------------------------------------

    rho, p_value = spearmanr(
        station_data["elevation_m"],
        station_data["average_rainfall_mm"]
    )

    abs_rho = abs(rho)

    if abs_rho < 0.20:
        strength = "Sangat lemah"
    elif abs_rho < 0.40:
        strength = "Lemah"
    elif abs_rho < 0.60:
        strength = "Sedang"
    elif abs_rho < 0.80:
        strength = "Kuat"
    else:
        strength = "Sangat kuat"

    if rho > 0:
        direction = "Positif"
    elif rho < 0:
        direction = "Negatif"
    else:
        direction = "Tidak menunjukkan arah hubungan"

    # -----------------------------------------------------
    # RINGKASAN ANALISIS
    # -----------------------------------------------------

    st.markdown("---")
    st.markdown("### Ringkasan Analisis")

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric("Jumlah Stasiun", f"{len(station_data):,}")

    with metric2:
        st.metric("Korelasi Spearman", f"{rho:.3f}")

    with metric3:
        st.metric("Kekuatan Hubungan", strength)

    # -----------------------------------------------------
    # KELOMPOK ELEVASI
    # -----------------------------------------------------

    st.markdown("### Perbandingan Curah Hujan Berdasarkan Elevasi")

    station_data["kelompok_elevasi"] = pd.qcut(
        station_data["elevation_m"],
        q=4,
        duplicates="drop"
    )

    elevation_summary = (
        station_data
        .groupby("kelompok_elevasi", observed=True)
        .agg(
            rata_rata_curah_hujan=("average_rainfall_mm", "mean"),
            jumlah_stasiun=("station_id", "nunique"),
            elevasi_min=("elevation_m", "min"),
            elevasi_max=("elevation_m", "max")
        )
        .reset_index()
    )

    elevation_summary["kelompok"] = elevation_summary.apply(
        lambda row: (
            f"{row['elevasi_min']:.0f}–"
            f"{row['elevasi_max']:.0f} meter"
        ),
        axis=1
    )

    elevation_summary = elevation_summary.sort_values(
        "elevasi_min"
    )

    fig_elevation = px.bar(
        elevation_summary,
        x="kelompok",
        y="rata_rata_curah_hujan",
        text="rata_rata_curah_hujan",
        color="rata_rata_curah_hujan",
        color_continuous_scale="Blues",
        custom_data=["jumlah_stasiun", "elevasi_min", "elevasi_max"],
        labels={
            "kelompok": "Kelompok Elevasi",
            "rata_rata_curah_hujan": "Rata-rata Curah Hujan (mm)"
        }
    )

    fig_elevation.update_traces(
        marker_color="#3978A8",
        texttemplate="%{text:.1f} mm",
        textposition="outside",
        textfont=dict(color="#1E293B", size=12),
        cliponaxis=False,
        hovertemplate=(
            "<b>Elevasi:</b> %{x}<br>"
            "<b>Rata-rata Curah Hujan:</b> %{y:.1f} mm<br>"
            "<b>Jumlah Stasiun:</b> %{customdata[0]}<extra></extra>"
        )
    )

    fig_elevation.update_layout(
        template="plotly_white",
        font=dict(color="#1E293B"),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        height=470,
        showlegend=False,
        coloraxis_showscale=False,
        xaxis_title="Kelompok Elevasi Stasiun",
        yaxis_title="Rata-rata Curah Hujan (mm)",
        margin=dict(l=20, r=30, t=30, b=20)
    )

    fig_elevation.update_xaxes(
        tickfont=dict(color="#334155", size=12),
        title_font=dict(color="#1E293B", size=13),
        showgrid=False,
        showline=True,
        linecolor="#CBD5E1"
    )

    fig_elevation.update_yaxes(
        tickfont=dict(color="#334155", size=12),
        title_font=dict(color="#1E293B", size=13),
        gridcolor="#E2E8F0",
        zerolinecolor="#CBD5E1"
    )

    st.plotly_chart(
        fig_elevation,
        use_container_width=True
    )

    # -----------------------------------------------------
    # INTERPRETASI HASIL
    # -----------------------------------------------------

    st.markdown("### Interpretasi Hasil")

    if p_value < 0.05:
        significance = (
            "Hubungan ini signifikan secara statistik "
            "pada taraf signifikansi 5%."
        )
    else:
        significance = (
            "Hubungan ini tidak signifikan secara statistik "
            "pada taraf signifikansi 5%."
        )

    if rho > 0:
        explanation = (
            "Secara umum, stasiun dengan elevasi lebih tinggi "
            "cenderung memiliki curah hujan lebih tinggi."
        )
    elif rho < 0:
        explanation = (
            "Secara umum, stasiun dengan elevasi lebih tinggi "
            "cenderung memiliki curah hujan lebih rendah."
        )
    else:
        explanation = (
            "Tidak terlihat kecenderungan hubungan positif "
            "maupun negatif berdasarkan korelasi Spearman."
        )

    st.info(
        f"**{explanation}** "
        f"Korelasi Spearman sebesar {rho:.3f}, dengan kekuatan "
        f"hubungan {strength.lower()}. {significance}"
    )

    st.caption(
        "Catatan: Grafik membandingkan rata-rata curah hujan "
        "antar kelompok elevasi berdasarkan kuartil distribusi "
        "elevasi stasiun. Jumlah stasiun tiap kelompok dapat berbeda. "
        "Korelasi menunjukkan hubungan statistik, bukan sebab-akibat."
    )

    # -----------------------------------------------------
    # TABEL RINGKASAN KELOMPOK ELEVASI
    # -----------------------------------------------------

    st.markdown("### Ringkasan Kelompok Elevasi")

    summary_display = elevation_summary[
        [
            "kelompok",
            "jumlah_stasiun",
            "rata_rata_curah_hujan",
            "elevasi_min",
            "elevasi_max"
        ]
    ].rename(
        columns={
            "kelompok": "Rentang Elevasi",
            "jumlah_stasiun": "Jumlah Stasiun",
            "rata_rata_curah_hujan": "Rata-rata Curah Hujan (mm)",
            "elevasi_min": "Elevasi Minimum (m)",
            "elevasi_max": "Elevasi Maksimum (m)"
        }
    )

    st.dataframe(
        summary_display,
        use_container_width=True,
        hide_index=True
    )

    # -----------------------------------------------------
    # DATA STASIUN
    # -----------------------------------------------------

    with st.expander("Lihat Data Seluruh Stasiun"):
        display_data = station_data.drop(
            columns=["kelompok_elevasi"]
        ).sort_values(
            "elevation_m",
            ascending=False
        ).rename(
            columns={
                "station_id": "ID Stasiun",
                "station_name": "Nama Stasiun",
                "district": "Kabupaten/Kota",
                "elevation_m": "Elevasi (meter)",
                "average_rainfall_mm": "Rata-rata Curah Hujan (mm)",
                "valid_months": "Observasi Valid"
            }
        )

        st.dataframe(
            display_data,
            use_container_width=True,
            hide_index=True
        )

    st.caption(
        f"Periode analisis: {start_year}–{end_year}. "
        f"Jumlah stasiun dianalisis: {len(station_data)}."
    )



# =========================================================
# PAGE 5: DETAIL STASIUN PENGAMATAN
# =========================================================

elif selected_page == "Detail Stasiun":

    st.markdown("## Detail Stasiun Pengamatan")
    st.write(
        "Lihat informasi curah hujan pada stasiun pengamatan "
        "tertentu berdasarkan kabupaten/kota, tahun, dan bulan."
    )

    # -----------------------------------------------------
    # FILTER WILAYAH DAN STASIUN
    # -----------------------------------------------------

    station_source = (
        df[[
            "station_id",
            "station_name",
            "district",
            "elevation_m",
            "latitude",
            "longitude"
        ]]
        .drop_duplicates(subset=["station_id"])
        .copy()
    )

    station_source = station_source.dropna(
        subset=["station_id", "district"]
    )

    district_options = sorted(
        station_source["district"].unique().tolist()
    )

    filter1, filter2 = st.columns(2)

    with filter1:
        selected_district = st.selectbox(
            "Pilih Kabupaten/Kota",
            district_options,
            key="detail_district"
        )

    district_stations = station_source[
        station_source["district"] == selected_district
    ].copy()

    district_stations = district_stations.sort_values(
        "station_name"
    )

    station_options = district_stations[
        "station_id"
    ].tolist()

    station_labels = {
        row["station_id"]: (
            f'{row["station_name"]} '
            f'(ID: {row["station_id"]})'
        )
        for _, row in district_stations.iterrows()
    }

    with filter2:
        selected_station = st.selectbox(
            "Pilih Stasiun Pengamatan",
            station_options,
            format_func=lambda x: station_labels.get(x, str(x)),
            key="detail_station"
        )

    # -----------------------------------------------------
    # FILTER WAKTU
    # -----------------------------------------------------

    month_names = {
        1: "Januari",
        2: "Februari",
        3: "Maret",
        4: "April",
        5: "Mei",
        6: "Juni",
        7: "Juli",
        8: "Agustus",
        9: "September",
        10: "Oktober",
        11: "November",
        12: "Desember"
    }

    time1, time2 = st.columns(2)

    with time1:
        selected_year = st.selectbox(
            "Pilih Tahun",
            sorted(df["year"].dropna().astype(int).unique()),
            index=sorted(
                df["year"].dropna().astype(int).unique()
            ).index(2025),
            key="detail_year"
        )

    with time2:
        selected_month = st.selectbox(
            "Pilih Bulan",
            list(month_names.keys()),
            format_func=lambda x: month_names[x],
            key="detail_month"
        )

    # -----------------------------------------------------
    # INFORMASI STASIUN
    # -----------------------------------------------------

    station_info = district_stations[
        district_stations["station_id"] == selected_station
    ].iloc[0]

    station_history = df[
        df["station_id"] == selected_station
    ].copy()

    station_history = station_history.sort_values(
        ["year", "month"]
    )

    selected_observation = station_history[
        (station_history["year"] == selected_year) &
        (station_history["month"] == selected_month)
    ]

    st.markdown("---")
    st.markdown("### Informasi Stasiun")

    info1, info2, info3 = st.columns(3)

    with info1:
        st.metric(
            "Nama Stasiun",
            str(station_info["station_name"])
        )

    with info2:
        elevation = station_info["elevation_m"]
        st.metric(
            "Elevasi",
            f"{elevation:.1f} meter"
            if pd.notna(elevation) else "Tidak tersedia"
        )

    with info3:
        st.metric(
            "Kabupaten/Kota",
            selected_district
        )

    # -----------------------------------------------------
    # CURAH HUJAN PADA PERIODE TERPILIH
    # -----------------------------------------------------

    st.markdown("### Hasil Pengamatan")

    if not selected_observation.empty:
        rainfall_value = selected_observation.iloc[0]["rainfall_mm"]

        if pd.notna(rainfall_value):
            st.metric(
                f"Curah Hujan {month_names[selected_month]} {selected_year}",
                f"{rainfall_value:,.1f} mm"
            )
            st.success(
                "Data curah hujan tersedia untuk periode yang dipilih."
            )
        else:
            st.warning(
                "Data curah hujan tidak tersedia untuk periode yang dipilih. "
                "Nilai kosong tidak dianggap sebagai 0 mm."
            )
    else:
        st.warning(
            "Tidak ditemukan catatan pengamatan untuk periode tersebut."
        )

    # -----------------------------------------------------
    # GRAFIK RIWAYAT CURAH HUJAN
    # -----------------------------------------------------

    st.markdown("---")
    st.markdown("### Riwayat Curah Hujan Bulanan")

    history_valid = station_history.dropna(
        subset=["rainfall_mm"]
    ).copy()

    if not history_valid.empty:

        history_valid["periode"] = (
            history_valid["year"].astype(int).astype(str)
            + " - "
            + history_valid["month"].map(month_names)
        )

        history_valid["periode_urut"] = (
            history_valid["year"] * 100
            + history_valid["month"]
        )

        history_valid = history_valid.sort_values(
            "periode_urut"
        )

        fig_history = px.line(
            history_valid,
            x="periode",
            y="rainfall_mm",
            markers=True,
            labels={
                "periode": "Periode Pengamatan",
                "rainfall_mm": "Curah Hujan (mm)"
            },
            title=(
                f"Riwayat Curah Hujan - "
                f"{station_info['station_name']}"
            )
        )

        fig_history.update_traces(
            line=dict(color="#2878A8", width=2),
            marker=dict(size=6)
        )

        fig_history.update_layout(
            template="plotly_white",
            height=430,
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF",
            font=dict(color="#1E293B"),
            xaxis=dict(
                title="Bulan dan Tahun",
                tickangle=-45
            ),
            yaxis_title="Curah Hujan (mm)",
            margin=dict(l=20, r=20, t=60, b=90)
        )

        st.plotly_chart(
            fig_history,
            use_container_width=True
        )

        # -------------------------------------------------
        # RINGKASAN RIWAYAT
        # -------------------------------------------------

        summary1, summary2, summary3 = st.columns(3)

        with summary1:
            st.metric(
                "Rata-rata Curah Hujan",
                f"{history_valid['rainfall_mm'].mean():,.1f} mm"
            )

        with summary2:
            st.metric(
                "Curah Hujan Tertinggi",
                f"{history_valid['rainfall_mm'].max():,.1f} mm"
            )

        with summary3:
            st.metric(
                "Jumlah Observasi Valid",
                f"{len(history_valid):,}"
            )

    else:
        st.info(
            "Belum terdapat data curah hujan valid untuk stasiun ini."
        )

    # -----------------------------------------------------
    # TABEL RIWAYAT PENGAMATAN
    # -----------------------------------------------------

    st.markdown("---")
    st.markdown("### Tabel Riwayat Pengamatan")

    table_data = station_history[
        ["year", "month", "rainfall_mm"]
    ].copy()

    table_data["Bulan"] = table_data["month"].map(month_names)

    table_data = table_data.rename(
        columns={
            "year": "Tahun",
            "rainfall_mm": "Curah Hujan (mm)"
        }
    )

    table_data = table_data[
        ["Tahun", "Bulan", "Curah Hujan (mm)"]
    ]

    table_data = table_data.sort_values(
        ["Tahun", "Bulan"]
    )

    st.dataframe(
        table_data,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Sumber data: SACA&D. Data kosong menunjukkan tidak ada "
        "observasi valid, bukan curah hujan sebesar 0 mm."
    )


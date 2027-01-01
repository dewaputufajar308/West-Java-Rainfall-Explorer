
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import json
import os
import textwrap
from pathlib import Path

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

/* =========================================
   TEMA DASAR - MENGIKUTI TEMA STREAMLIT
========================================= */

:root {
    color-scheme: light dark;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"] {
    background-color: var(--background-color) !important;
    color: var(--text-color) !important;
}

[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] p,
[data-testid="stMain"] label,
[data-testid="stMain"] span {
    color: var(--text-color);
}

/* Identitas judul */
.main-header {
    font-size: 30px;
    font-weight: 750;
    color: var(--text-color) !important;
    margin-bottom: 2px;
}

.sub-header {
    font-size: 14px;
    color: var(--text-color) !important;
    opacity: 0.72;
    margin-bottom: 24px;
}

.section-header {
    font-size: 20px;
    font-weight: 650;
    color: var(--text-color) !important;
    margin-top: 18px;
    margin-bottom: 12px;
}

/* =========================================
   SIDEBAR
========================================= */

section[data-testid="stSidebar"] {
    background-color: #142B45 !important;
}

/* Sidebar terbuka */
section[data-testid="stSidebar"][aria-expanded="true"] {
    width: 270px !important;
    min-width: 270px !important;
}

/* Sidebar tertutup: lepaskan ruang layout */
section[data-testid="stSidebar"][aria-expanded="false"] {
    width: 0 !important;
    min-width: 0 !important;
    flex: 0 0 0 !important;
    overflow: hidden !important;
}

section[data-testid="stSidebar"] > div {
    background-color: #142B45 !important;
}

/* Tulisan sidebar */
section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    font-size: 20px !important;
    line-height: 1.4 !important;
}

/* Navigasi */
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    min-height: 44px !important;
    padding: 9px 10px !important;
    margin-bottom: 5px !important;
    border-radius: 8px !important;
    cursor: pointer !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    font-size: 16px !important;
    line-height: 1.4 !important;
    font-weight: 500 !important;
}

/* Hover navigasi */
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background-color: rgba(255,255,255,0.12) !important;
}

/* =========================================
   TOMBOL BUKA DAN TUTUP SIDEBAR
========================================= */

/* Tombol bawaan Streamlit */
[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarExpandButton"],
[data-testid="collapsedControl"] {
    visibility: visible !important;
    opacity: 1 !important;
}

/* Ukuran area tombol */
[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarExpandButton"] button,
[data-testid="collapsedControl"] button {
    min-width: 42px !important;
    min-height: 42px !important;
    cursor: pointer !important;
}

/* Jangan sembunyikan tombol berdasarkan posisi */

/* =========================================
   KARTU STATISTIK
========================================= */

div[data-testid="stMetric"] {
    background-color: var(--secondary-background-color) !important;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid rgba(128,128,128,0.25);
    min-width: 0;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricValue"],
div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
    color: var(--text-color) !important;
}

/* =========================================
   INPUT DAN KOMPONEN
========================================= */

[data-testid="stAlert"] {
    color: var(--text-color);
}

[data-testid="stTextInput"],
[data-testid="stSelectbox"],
[data-testid="stMultiSelect"],
[data-testid="stDateInput"] {
    max-width: 100%;
}

/* =========================================
   GRAFIK DAN TABEL
========================================= */

[data-testid="stPlotlyChart"],
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    width: 100%;
    max-width: 100%;
    min-width: 0;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

/* =========================================
   TABLET
========================================= */

@media screen and (max-width: 992px) {

    [data-testid="stMainBlockContainer"] {
        padding-left: 2rem;
        padding-right: 2rem;
    }

    .main-header {
        font-size: 27px;
    }

    .section-header {
        font-size: 19px;
    }

    div[data-testid="stMetric"] {
        padding: 14px;
    }
}

/* =========================================
   MOBILE
========================================= */

@media screen and (max-width: 768px) {

    [data-testid="stMainBlockContainer"] {
        padding-left: 1rem;
        padding-right: 1rem;
        padding-top: 1rem;
    }

    .main-header {
        font-size: 23px;
        line-height: 1.3;
    }

    .sub-header {
        font-size: 13px;
        margin-bottom: 18px;
    }

    .section-header {
        font-size: 18px;
        margin-top: 14px;
    }

    section[data-testid="stSidebar"][aria-expanded="true"] {
        width: min(280px, 82vw) !important;
        min-width: min(280px, 82vw) !important;
    }

    section[data-testid="stSidebar"][aria-expanded="false"] {
        width: 0 !important;
        min-width: 0 !important;
        flex: 0 0 0 !important;
    }

    section[data-testid="stSidebar"] > div {
        width: 100% !important;
    }

    section[data-testid="stSidebar"] div[role="radiogroup"] label {
        min-height: 46px !important;
        padding: 10px 12px !important;
    }

    section[data-testid="stSidebar"] div[role="radiogroup"] label p {
        font-size: 16px !important;
    }

    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="stSidebarExpandButton"] button,
    [data-testid="collapsedControl"] button {
        min-width: 44px !important;
        min-height: 44px !important;
    }

    [data-testid="stPlotlyChart"] {
        width: 100% !important;
        max-width: 100% !important;
        overflow: hidden;
    }

    div[data-testid="stMetric"] {
        padding: 12px;
        border-radius: 10px;
    }

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        font-size: 22px;
        overflow-wrap: anywhere;
    }

    div[data-testid="stMetric"] label {
        font-size: 12px;
    }

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        overflow-x: auto;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 5px;
        overflow-x: auto;
    }
}

/* =========================================
   MOBILE KECIL
========================================= */

@media screen and (max-width: 480px) {

    [data-testid="stMainBlockContainer"] {
        padding-left: 0.75rem;
        padding-right: 0.75rem;
    }

    .main-header {
        font-size: 21px;
    }

    .section-header {
        font-size: 17px;
    }

    div[data-testid="stMetric"] {
        padding: 10px;
    }

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        font-size: 20px;
    }
}


/* =========================================
   HERO HEADER
========================================= */

.hero-header {
    position: relative;
    overflow: hidden;
    min-height: 155px;
    padding: 30px 36px;
    margin-bottom: 24px;
    border-radius: 15px;
    background-size: cover;
    background-position: center 48%;
    display: flex;
    align-items: center;
    box-shadow: 0 5px 18px rgba(15,35,60,0.15);
}

.hero-content {
    position: relative;
    z-index: 2;
    border-left: 5px solid #7DD3FC;
    padding-left: 22px;
}

.hero-eyebrow {
    color: #7DD3FC !important;
    font-size: 13px;
    font-weight: 750;
    letter-spacing: 1.2px;
    margin-bottom: 5px;
}

.hero-title {
    color: #FFFFFF !important;
    font-size: 31px;
    line-height: 1.2;
    font-weight: 800;
    margin: 0 0 8px 0;
}

.hero-subtitle {
    color: #FFFFFF !important;
    font-size: 14px;
    margin: 0;
}

/* =========================================
   KPI CARDS
========================================= */

.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 14px;
    margin: 10px 0 22px 0;
}

.kpi-card {
    display: flex;
    align-items: center;
    gap: 13px;
    padding: 17px 15px;
    border-radius: 13px;
    border: 1px solid var(--kpi-border);
    background: var(--kpi-bg);
    min-width: 0;
}

.kpi-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    width: 48px;
    height: 48px;
    border-radius: 11px;
    background: var(--kpi-icon-bg);
    color: var(--kpi-color);
}


.kpi-icon .kpi-emoji {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 100%;
    height: 100%;
    font-size: 25px;
    line-height: 1;
}

.kpi-icon svg {
    width: 28px;
    height: 28px;
    stroke: currentColor;
}

.kpi-divider {
    width: 1px;
    height: 43px;
    background: var(--kpi-border);
    flex-shrink: 0;
}

.kpi-label {
    font-size: 12px;
    color: var(--text-color);
    opacity: 0.8;
    margin-bottom: 4px;
}

.kpi-value {
    font-size: 27px;
    line-height: 1.2;
    font-weight: 800;
    color: var(--text-color);
    overflow-wrap: anywhere;
}

.kpi-blue {
    --kpi-bg: #EFF7FF;
    --kpi-border: #B7D9FA;
    --kpi-icon-bg: #DCEEFF;
    --kpi-color: #1672C4;
}

.kpi-green {
    --kpi-bg: #F0FAF3;
    --kpi-border: #B9E4C5;
    --kpi-icon-bg: #DDF4E4;
    --kpi-color: #159447;
}

.kpi-purple {
    --kpi-bg: #F7F3FF;
    --kpi-border: #D9C9FA;
    --kpi-icon-bg: #EAE1FF;
    --kpi-color: #7544C8;
}

.kpi-yellow {
    --kpi-bg: #FFFAEC;
    --kpi-border: #F4D991;
    --kpi-icon-bg: #FFF0C2;
    --kpi-color: #C58A00;
}

@media (max-width: 900px) {
    .kpi-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media (max-width: 600px) {
    .hero-header {
        min-height: 135px;
        padding: 22px 18px;
    }

    .hero-title {
        font-size: 23px;
    }

    .hero-subtitle {
        font-size: 12px;
    }

    .kpi-grid {
        grid-template-columns: 1fr;
        gap: 10px;
    }

    .kpi-card {
        padding: 13px;
    }
}


/* =========================================
   KPI CARD - KONSISTENSI LIGHT & DARK MODE
========================================= */

.kpi-card .kpi-label {
    color: #475569 !important;
    opacity: 1 !important;
}

.kpi-card .kpi-value {
    color: #142B45 !important;
}

.kpi-card .kpi-divider {
    opacity: 0.8;
}



/* =========================================
   DROPDOWN LABEL - LIGHT & DARK MODE
========================================= */

/* Dark Mode */
html[data-theme="dark"] div[data-testid="stSelectbox"] label,
[data-theme="dark"] div[data-testid="stSelectbox"] label {
    color: #FFFFFF !important;
}

/* Light Mode */
html[data-theme="light"] div[data-testid="stSelectbox"] label,
[data-theme="light"] div[data-testid="stSelectbox"] label {
    color: #142B45 !important;
}

/* Memastikan teks label ikut terbaca */
div[data-testid="stSelectbox"] label p {
    color: inherit !important;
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

st.sidebar.caption("APPLICATION DEVELOPED BY")

st.sidebar.markdown(
    "**Dewa Putu Fajar W**"
)

st.sidebar.caption("Telkom University")

st.sidebar.markdown("---")

st.sidebar.markdown("---")

# =========================================================
# GLOBAL HEADER
# =========================================================

# GLOBAL HERO HEADER
banner_path = (
    Path(__file__).parent
    / "assets"
    / "west_java_mountain_banner.png"
)

import base64

banner_base64 = base64.b64encode(
    banner_path.read_bytes()
).decode("utf-8")

st.html(
    textwrap.dedent(f"""
    <div class="hero-header"
         style="background-image:
         linear-gradient(90deg,
         rgba(8,35,65,0.94) 0%,
         rgba(8,35,65,0.78) 48%,
         rgba(8,35,65,0.15) 100%),
         url('data:image/png;base64,{banner_base64}');">

        <div class="hero-content">
            <div class="hero-eyebrow">
                WEST JAVA RAINFALL EXPLORER
            </div>

            <div class="hero-title">
                Jelajah Curah Hujan Jawa Barat
            </div>

            <div class="hero-subtitle">
                Analisis Historis Curah Hujan
                &nbsp;|&nbsp; Jawa Barat, Indonesia
                &nbsp;|&nbsp; 2021–2025
            </div>
        </div>
    </div>
    """)
)

# =========================================================
# PAGE 1: OVERVIEW
# =========================================================

if selected_page == "Ringkasan":

    st.markdown("## Ringkasan Curah Hujan Wilayah")

    st.write(
        "Jelajahi persebaran dan karakteristik curah hujan "
        "di kabupaten/kota Provinsi Jawa Barat selama periode 2021–2025."
    )

    # -----------------------------------------------------
    # PERSIAPAN DATA
    # -----------------------------------------------------

    valid = df.dropna(subset=["rainfall_mm"]).copy()

    station_average = (
        valid.groupby(
            ["district", "station_id"],
            as_index=False
        )["rainfall_mm"].mean()
    )

    regional_average = (
        station_average.groupby(
            "district",
            as_index=False
        )
        .agg(
            average_rainfall_mm=("rainfall_mm", "mean"),
            station_count=("station_id", "nunique")
        )
    )

    completeness = len(valid) / len(df) * 100

    # Urutkan wilayah berdasarkan rata-rata curah hujan
    ranking_all = regional_average.sort_values(
        "average_rainfall_mm",
        ascending=False
    )

    highest = ranking_all.iloc[0]
    lowest = ranking_all.iloc[-1]

    rainfall_difference = (
        highest["average_rainfall_mm"]
        - lowest["average_rainfall_mm"]
    )

    # -----------------------------------------------------
    # INDIKATOR UTAMA
    # -----------------------------------------------------

    st.markdown("### Gambaran Umum Data")

    station_total = df["station_id"].nunique()
    district_total = df["district"].nunique()
    valid_total = len(valid)

    st.html(f"""
        <div class="kpi-grid">

            <div class="kpi-card kpi-blue">
                <div class="kpi-icon">
                    <span class="kpi-emoji">&#128225;</span>
                </div>
                <div class="kpi-divider"></div>
                <div>
                    <div class="kpi-label">Jumlah Stasiun</div>
                    <div class="kpi-value">{station_total:,}</div>
                </div>
            </div>

            <div class="kpi-card kpi-green">
                <div class="kpi-icon">
                    <span class="kpi-emoji">&#128205;</span>
                </div>
                <div class="kpi-divider"></div>
                <div>
                    <div class="kpi-label">Kabupaten/Kota</div>
                    <div class="kpi-value">{district_total:,}</div>
                </div>
            </div>

            <div class="kpi-card kpi-purple">
                <div class="kpi-icon">
                    <span class="kpi-emoji">&#128451;</span>
                </div>
                <div class="kpi-divider"></div>
                <div>
                    <div class="kpi-label">Observasi Valid</div>
                    <div class="kpi-value">{valid_total:,}</div>
                </div>
            </div>

            <div class="kpi-card kpi-yellow">
                <div class="kpi-icon">
                    <span class="kpi-emoji">&#128202;</span>
                </div>
                <div class="kpi-divider"></div>
                <div>
                    <div class="kpi-label">Kelengkapan Data</div>
                    <div class="kpi-value">{completeness:.1f}%</div>
                </div>
            </div>

        </div>
        """)

    st.markdown("---")

    # -----------------------------------------------------
    # BAGIAN VISUALISASI DAN PANEL INSIGHT
    # -----------------------------------------------------

    main_col, insight_col = st.columns(
        [1.8, 1.2],
        gap="large"
    )

    with main_col:

    # -------------------------------------------------
    # PETA PERSEBARAN CURAH HUJAN
    # -------------------------------------------------


        st.markdown("### Sebaran Curah Hujan per Wilayah")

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

        fig_map = px.choropleth_map(
            regional_average,
            geojson=map_geojson,
            locations="district",
            featureidkey="properties.wadmkk",
            color="average_rainfall_mm",
            color_continuous_scale="Blues",
            map_style="carto-positron",
            zoom=6.7,
            center={
                "lat": -6.85,
                "lon": 107.6
            },
            opacity=0.80,
            hover_name="district",
            hover_data={
                "average_rainfall_mm": ":.1f",
                "station_count": True,
                "district": False
            },
            labels={
                "average_rainfall_mm": "Rata-rata Curah Hujan (mm)",
                "station_count": "Jumlah Stasiun"
            }
        )

        fig_map.update_traces(
            marker_line_width=1,
            marker_line_color="white"
        )

        fig_map.update_layout(
            template="plotly_white",
            font=dict(color="#1E293B"),
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF",
            height=520,
            margin=dict(
                l=0,
                r=0,
                t=10,
                b=0
            ),
            coloraxis_colorbar=dict(
                title="Curah Hujan (mm)",
                tickfont=dict(color="#1E293B"),
                title_font=dict(color="#1E293B")
            )
        )

        st.plotly_chart(
            fig_map,
            use_container_width=True
        )

        st.caption(
            "Warna biru yang semakin gelap menunjukkan "
            "rata-rata curah hujan yang semakin tinggi. "
            "Wilayah tanpa stasiun terpilih tidak memiliki data."
        )

    # -------------------------------------------------
    # GRAFIK PERINGKAT WILAYAH
    # -------------------------------------------------


        st.markdown("### 10 Wilayah dengan Curah Hujan Tertinggi")

        ranking = (
            regional_average
            .sort_values(
                "average_rainfall_mm",
                ascending=False
            )
            .head(10)
            .sort_values(
                "average_rainfall_mm",
                ascending=True
            )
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
            cliponaxis=False,
            textfont=dict(
                color="#1E293B",
                size=11
            )
        )

        fig_rank.update_layout(
            template="plotly_white",
            font=dict(
                color="#1E293B",
                size=11
            ),
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF",
            height=430,
            showlegend=False,
            coloraxis_showscale=False,
            margin=dict(
                l=5,
                r=35,
                t=10,
                b=45
            ),
            yaxis_title=None,
            xaxis_title="Rata-rata Curah Hujan (mm)",
            xaxis=dict(
                showgrid=True,
                gridcolor="#E5E7EB",
                zeroline=False
            ),
            yaxis=dict(
                tickfont=dict(
                    color="#1E293B"
                )
            )
        )

        st.plotly_chart(
            fig_rank,
            use_container_width=True
        )

        st.caption(
            "Peringkat disusun berdasarkan rata-rata curah hujan "
            "setiap kabupaten/kota selama 2021–2025."
        )

# -----------------------------------------------------

    # PANEL INSIGHT ANALISIS
    # -----------------------------------------------------

    with insight_col:

        st.markdown("### Insight Analisis")

        # Wilayah tertinggi
        with st.container(border=True):

            st.markdown("#### Curah Hujan Tertinggi")

            st.markdown(
                f"**{highest['district']}**"
            )

            st.markdown(
                f"<h2 style='color:#1769AA; margin:4px 0;'>"
                f"{highest['average_rainfall_mm']:.1f} mm"
                f"</h2>",
                unsafe_allow_html=True
            )

            st.caption(
                f"Berdasarkan {int(highest['station_count'])} "
                "stasiun pengamatan."
            )

            st.divider()

            st.markdown("#### Curah Hujan Terendah")

            st.markdown(
                f"**{lowest['district']}**"
            )

            st.markdown(
                f"<h2 style='color:#1769AA; margin:4px 0;'>"
                f"{lowest['average_rainfall_mm']:.1f} mm"
                f"</h2>",
                unsafe_allow_html=True
            )

            st.caption(
                f"Berdasarkan {int(lowest['station_count'])} "
                "stasiun pengamatan."
            )

            st.divider()

            st.markdown("#### Selisih Rata-rata")

            st.metric(
                "Perbedaan Curah Hujan",
                f"{rainfall_difference:.1f} mm"
            )

            st.write(
                f"**{highest['district']}** memiliki rata-rata "
                f"curah hujan {rainfall_difference:.1f} mm lebih tinggi "
                f"dibandingkan **{lowest['district']}**."
            )

        # -------------------------------------------------
        # PETUNJUK MEMBACA VISUALISASI
        # -------------------------------------------------

        with st.container(border=True):

            st.markdown("#### Cara Membaca Grafik")

            st.write(
                "**Peta wilayah:** Warna biru yang lebih gelap "
                "menunjukkan rata-rata curah hujan yang lebih tinggi."
            )

            st.write(
                "**Grafik peringkat:** Menampilkan sepuluh "
                "kabupaten/kota dengan rata-rata curah hujan tertinggi."
            )

            st.write(
                "**Satuan:** Seluruh nilai curah hujan dinyatakan "
                "dalam milimeter (mm)."
            )

    # -----------------------------------------------------
    # CATATAN METODOLOGI
    # -----------------------------------------------------

    st.markdown("---")

    st.caption(
        "Catatan metodologi: Rata-rata wilayah dihitung dengan "
        "menghitung rata-rata observasi bulanan valid pada setiap "
        "stasiun terlebih dahulu, kemudian merata-ratakannya "
        "antarstasiun. Hasil ini merupakan perbandingan eksploratif "
        "dan bukan estimasi curah hujan wilayah melalui interpolasi spasial."
    )

# =========================================================

# PAGE 2: REGIONAL COMPARISON
# =========================================================

elif selected_page == "Perbandingan Wilayah":

    # Ukuran teks pilihan wilayah diperbesar
    st.markdown(
        """
        <style>
        div[data-testid="stSelectbox"] label {
            font-size: 14px !important;
            font-weight: 600 !important;
            color: var(--text-color) !important;
        }

        div[data-testid="stSelectbox"] div[data-baseweb="select"] {
            font-size: 16px !important;
        }

        div[data-testid="stSelectbox"] div[data-baseweb="select"] * {
            font-size: 16px !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.markdown("## Perbandingan Curah Hujan Antarwilayah")
    st.write(
        "Bandingkan rata-rata curah hujan antara dua "
        "kabupaten/kota di Jawa Barat pada periode yang dipilih."
    )

    # FILTER
    available_regions = sorted(
        df["district"].dropna().unique().tolist()
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        region_1 = st.selectbox(
            "Pilih Wilayah Pertama",
            available_regions,
            key="comparison_region_1"
        )

    with col2:
        region_2_options = [
            r for r in available_regions if r != region_1
        ]

        region_2 = st.selectbox(
            "Pilih Wilayah Kedua",
            region_2_options,
            key="comparison_region_2"
        )

    with col3:
        selected_years = st.slider(
            "Rentang Tahun",
            2021, 2025, (2021, 2025),
            key="comparison_years"
        )

    # DATA PREPARATION
    comparison_data = df[
        (df["district"].isin([region_1, region_2])) &
        (df["year"].between(*selected_years))
    ].dropna(subset=["rainfall_mm"]).copy()

    if comparison_data.empty:
        st.warning("Tidak ada data valid untuk pilihan tersebut.")

    else:
        station_average = (
            comparison_data
            .groupby(["district", "station_id"], as_index=False)
            .agg(
                average_rainfall_mm=("rainfall_mm", "mean"),
                valid_months=("rainfall_mm", "count")
            )
        )

        comparison_summary = (
            station_average
            .groupby("district", as_index=False)
            .agg(
                average_rainfall_mm=("average_rainfall_mm", "mean"),
                station_count=("station_id", "nunique"),
                total_observations=("valid_months", "sum")
            )
            .set_index("district")
            .reindex([region_1, region_2])
            .reset_index()
        )

        value_1 = comparison_summary.loc[
            comparison_summary["district"] == region_1,
            "average_rainfall_mm"
        ].iloc[0]

        value_2 = comparison_summary.loc[
            comparison_summary["district"] == region_2,
            "average_rainfall_mm"
        ].iloc[0]

        # KPI
        st.markdown("---")
        st.markdown("### Ringkasan Perbandingan")

        m1, m2, m3 = st.columns(3)

        m1.metric(
            region_1,
            f"{value_1:.1f} mm"
            if pd.notna(value_1) else "Tidak tersedia"
        )

        m2.metric(
            region_2,
            f"{value_2:.1f} mm"
            if pd.notna(value_2) else "Tidak tersedia"
        )

        m3.metric(
            "Selisih Rata-rata",
            f"{abs(value_1 - value_2):.1f} mm"
            if pd.notna(value_1) and pd.notna(value_2)
            else "Tidak tersedia"
        )

        st.markdown("---")

        # TWO-COLUMN LAYOUT
        chart_col, insight_col = st.columns([1.8, 1], gap="large")

        with chart_col:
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
                    color_discrete_sequence=[
                        "#174A7E", "#78B7D0"
                    ],
                    labels={
                        "district": "Kabupaten/Kota",
                        "average_rainfall_mm":
                            "Rata-rata Curah Hujan (mm)"
                    }
                )

                fig_comparison.update_traces(
                    texttemplate="%{text:.1f} mm",
                    textposition="outside",
                    cliponaxis=False
                )

                fig_comparison.update_layout(
                    template="plotly_white",
                    paper_bgcolor="#FFFFFF",
                    plot_bgcolor="#FFFFFF",
                    font=dict(color="#1E293B", size=12),
                    height=430,
                    showlegend=False,
                    margin=dict(l=55, r=40, t=45, b=65),

                    xaxis=dict(
                        title=dict(
                            text="Kabupaten/Kota",
                            font=dict(color="#1E293B", size=14)
                        ),
                        tickfont=dict(
                            color="#1E293B",
                            size=13
                        ),
                        showgrid=True,
                        gridcolor="#D5DCE5",
                        gridwidth=1,
                        showline=True,
                        linecolor="#64748B",
                        linewidth=1,
                        zeroline=False
                    ),

                    yaxis=dict(
                        title=dict(
                            text="Rata-rata Curah Hujan (mm)",
                            font=dict(color="#1E293B", size=14)
                        ),
                        tickfont=dict(
                            color="#1E293B",
                            size=12
                        ),
                        rangemode="tozero",
                        showgrid=True,
                        gridcolor="#D5DCE5",
                        gridwidth=1,
                        showline=True,
                        linecolor="#64748B",
                        linewidth=1,
                        zeroline=True,
                        zerolinecolor="#94A3B8"
                    )
                )

                st.plotly_chart(
                    fig_comparison,
                    use_container_width=True
                )

            st.caption(
                "Grafik memperlihatkan rata-rata curah hujan "
                "berdasarkan stasiun pengamatan."
            )

        # INSIGHT PANEL
        with insight_col:
            st.markdown("### Insight Analisis")

            with st.container(border=True):
                if pd.notna(value_1) and pd.notna(value_2):

                    difference = abs(value_1 - value_2)

                    st.markdown("#### Wilayah dengan Curah Hujan Tertinggi")

                    if value_1 > value_2:
                        higher_region = region_1
                        lower_region = region_2
                        higher_value = value_1
                        lower_value = value_2

                    elif value_2 > value_1:
                        higher_region = region_2
                        lower_region = region_1
                        higher_value = value_2
                        lower_value = value_1

                    else:
                        higher_region = None

                    if higher_region is not None:
                        st.markdown(
                            f"""
                            <div style="
                                background-color: #E8F2FA;
                                color: #174A7E;
                                padding: 13px 16px;
                                border-radius: 9px;
                                border: 1px solid #C5D9EA;
                                font-size: 17px;
                                font-weight: 700;
                            ">
                                {higher_region}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        st.markdown(
                            f"## {higher_value:.1f} mm"
                        )
                        st.write(
                            f"Lebih tinggi dibandingkan "
                            f"{lower_region}."
                        )

                        st.divider()

                        st.markdown("#### Selisih Rata-rata")
                        st.metric(
                            "Perbedaan Curah Hujan",
                            f"{difference:.1f} mm"
                        )

                        if lower_value > 0:
                            percentage = (
                                difference / lower_value
                            ) * 100

                            st.caption(
                                f"Sekitar {percentage:.1f}% lebih tinggi "
                                f"dibandingkan wilayah lainnya."
                            )

                    else:
                        st.info(
                            "Kedua wilayah memiliki rata-rata "
                            "curah hujan yang sama."
                        )

                    st.divider()
                    st.markdown("#### Periode Analisis")
                    st.write(
                        f"{selected_years[0]}–{selected_years[1]}"
                    )

                else:
                    st.warning(
                        "Insight belum dapat dibuat karena "
                        "salah satu wilayah tidak memiliki data valid."
                    )

        # DATA TABLE
        st.markdown("---")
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
            f"{selected_years[1]}. Rata-rata dihitung dengan "
            "merata-ratakan observasi valid per stasiun, "
            "kemudian antarstasiun."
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
        valid_data["district"].dropna().unique().tolist()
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

    station_monthly = (
        filtered
        .groupby(
            ["station_id", "month"],
            as_index=False
        )
        .agg(
            rainfall_mm=("rainfall_mm", "mean")
        )
    )

    monthly_summary = (
        station_monthly
        .groupby("month", as_index=False)
        .agg(
            average_rainfall_mm=("rainfall_mm", "mean"),
            station_count=("station_id", "nunique")
        )
    )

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

    monthly_summary["nama_bulan"] = (
        monthly_summary["month"].map(month_names)
    )

    st.markdown("---")

    # -----------------------------------------------------
    # VALIDASI DATA
    # -----------------------------------------------------

    if monthly_summary.empty:

        st.warning(
            "Tidak tersedia data curah hujan valid "
            "untuk wilayah dan periode yang dipilih."
        )

    else:

        # -------------------------------------------------
        # STATISTIK
        # -------------------------------------------------

        highest_month = monthly_summary.loc[
            monthly_summary["average_rainfall_mm"].idxmax()
        ]

        lowest_month = monthly_summary.loc[
            monthly_summary["average_rainfall_mm"].idxmin()
        ]

        average_rainfall = (
            monthly_summary["average_rainfall_mm"].mean()
        )

        total_stations = (
            filtered["station_id"].nunique()
        )

        st.markdown("### Ringkasan Tren Curah Hujan")

        metric1, metric2, metric3 = st.columns(3)

        with metric1:
            st.metric(
                "Rata-rata Curah Hujan",
                f"{average_rainfall:.1f} mm"
            )

        with metric2:
            st.metric(
                "Bulan Tertinggi",
                highest_month["nama_bulan"]
            )

            st.caption(
                f"{highest_month['average_rainfall_mm']:.1f} mm"
            )

        with metric3:
            st.metric(
                "Bulan Terendah",
                lowest_month["nama_bulan"]
            )

            st.caption(
                f"{lowest_month['average_rainfall_mm']:.1f} mm"
            )

        st.markdown("---")

        # -------------------------------------------------
        # GRAFIK DAN INSIGHT ANALISIS
        # -------------------------------------------------

        chart_col, insight_col = st.columns([2, 1])

        with chart_col:

            st.markdown("### Grafik Tren Curah Hujan")

            fig_trend = px.line(
                monthly_summary.sort_values("month"),
                x="nama_bulan",
                y="average_rainfall_mm",
                markers=True,
                custom_data=["station_count"],
                labels={
                    "nama_bulan": "Bulan",
                    "average_rainfall_mm":
                        "Rata-rata Curah Hujan (mm)"
                }
            )

            fig_trend.update_traces(
                line=dict(
                    color="#1769AA",
                    width=3
                ),
                marker=dict(
                    size=9,
                    color="#1769AA"
                ),
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    "Rata-rata: %{y:.1f} mm<br>"
                    "Jumlah stasiun: %{customdata[0]}"
                    "<extra></extra>"
                )
            )

            fig_trend.update_layout(
                template="plotly_white",
                paper_bgcolor="#FFFFFF",
                plot_bgcolor="#FFFFFF",
                font=dict(
                    color="#1E293B",
                    size=12
                ),
                height=470,
                margin=dict(
                    l=65,
                    r=25,
                    t=30,
                    b=75
                ),
                xaxis=dict(
                    title=dict(
                        text="Bulan",
                        font=dict(color="#1E293B", size=14)
                    ),
                    tickfont=dict(
                        color="#1E293B",
                        size=11
                    ),
                    tickangle=-35,
                    showgrid=True,
                    gridcolor="#D5DCE5",
                    gridwidth=1,
                    showline=True,
                    linecolor="#64748B",
                    linewidth=1
                ),
                yaxis=dict(
                    title=dict(
                        text="Rata-rata Curah Hujan (mm)",
                        font=dict(color="#1E293B", size=14)
                    ),
                    tickfont=dict(
                        color="#1E293B",
                        size=12
                    ),
                    rangemode="tozero",
                    showgrid=True,
                    gridcolor="#D5DCE5",
                    gridwidth=1,
                    showline=True,
                    linecolor="#64748B",
                    linewidth=1,
                    zeroline=True,
                    zerolinecolor="#94A3B8"
                )
            )

            st.plotly_chart(
                fig_trend,
                use_container_width=True
            )

        # -------------------------------------------------
        # PANEL INSIGHT
        # -------------------------------------------------

        with insight_col:

            st.markdown("### Insight Analisis")

            with st.container(border=True):

                st.markdown("#### Curah Hujan Tertinggi")

                st.markdown(
                    f"""
                    <div style="
                        background-color:#E6F1FA;
                        color:#174A7E;
                        padding:12px 15px;
                        border-radius:8px;
                        font-size:17px;
                        font-weight:600;
                    ">
                        {highest_month['nama_bulan']}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.markdown(
                    f"## {highest_month['average_rainfall_mm']:.1f} mm"
                )

                st.caption(
                    "Bulan dengan rata-rata curah hujan tertinggi."
                )

                st.divider()

                st.markdown("#### Curah Hujan Terendah")

                st.markdown(
                    f"""
                    <div style="
                        background-color:#F1F5F9;
                        color:#334155;
                        padding:12px 15px;
                        border-radius:8px;
                        font-size:17px;
                        font-weight:600;
                    ">
                        {lowest_month['nama_bulan']}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.markdown(
                    f"## {lowest_month['average_rainfall_mm']:.1f} mm"
                )

                st.caption(
                    "Bulan dengan rata-rata curah hujan terendah."
                )

                st.divider()

                st.markdown("#### Informasi Analisis")

                st.write(
                    f"**Wilayah:** {selected_district}"
                )

                st.write(
                    f"**Periode:** {start_year}–{end_year}"
                )

                st.write(
                    f"**Jumlah stasiun:** {total_stations}"
                )

        st.caption(
            "Setiap titik menunjukkan rata-rata curah hujan "
            "bulanan antarstasiun. Arahkan kursor ke titik "
            "untuk melihat jumlah stasiun yang berkontribusi."
        )

        # -------------------------------------------------
        # TABEL DATA BULANAN
        # -------------------------------------------------

        st.markdown("---")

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

        st.caption(
            f"Analisis mencakup wilayah {selected_district} "
            f"pada periode {start_year}–{end_year}. "
            "Bulan tanpa observasi valid tidak dianggap "
            "memiliki curah hujan nol."
        )



# =========================================================

# =========================================================

# =========================================================

# =========================================================
# PAGE 4: HUBUNGAN ELEVASI DAN CURAH HUJAN
# =========================================================

elif selected_page == "Hubungan Elevasi":

    from scipy.stats import spearmanr

    st.markdown("## Hubungan Elevasi dan Curah Hujan")

    st.write(
        "Analisis hubungan antara ketinggian stasiun pengamatan "
        "dan rata-rata curah hujan di Jawa Barat."
    )

    # -----------------------------------------------------
    # FILTER TAHUN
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
    # PERSIAPAN DATA STASIUN
    # -----------------------------------------------------

    filtered = df[
        df["year"].between(start_year, end_year)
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

    station_data = station_data[
        np.isfinite(station_data["elevation_m"]) &
        np.isfinite(station_data["average_rainfall_mm"])
    ].copy()

    if len(station_data) < 3:

        st.warning(
            "Jumlah stasiun dengan data valid belum mencukupi "
            "untuk melakukan analisis."
        )

    else:

        # -------------------------------------------------
        # KORELASI SPEARMAN
        # -------------------------------------------------

        rho, p_value = spearmanr(
            station_data["elevation_m"],
            station_data["average_rainfall_mm"]
        )

        if not np.isfinite(rho):
            rho = 0.0

        if not np.isfinite(p_value):
            p_value = 1.0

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
            explanation = (
                "Stasiun dengan elevasi lebih tinggi cenderung "
                "memiliki rata-rata curah hujan lebih tinggi."
            )
        elif rho < 0:
            direction = "Negatif"
            explanation = (
                "Stasiun dengan elevasi lebih tinggi cenderung "
                "memiliki rata-rata curah hujan lebih rendah."
            )
        else:
            direction = "Tidak ada arah hubungan"
            explanation = (
                "Tidak terlihat kecenderungan hubungan positif "
                "maupun negatif antara elevasi dan curah hujan."
            )

        significance = (
            "Signifikan secara statistik"
            if p_value < 0.05
            else "Tidak signifikan secara statistik"
        )

        # -------------------------------------------------
        # KELOMPOKKAN STASIUN BERDASARKAN ELEVASI
        # -------------------------------------------------

        station_data["kelompok_elevasi"] = pd.qcut(
            station_data["elevation_m"],
            q=4,
            duplicates="drop"
        )

        elevation_summary = (
            station_data
            .groupby("kelompok_elevasi", observed=True)
            .agg(
                rata_rata_curah_hujan=(
                    "average_rainfall_mm", "mean"
                ),
                jumlah_stasiun=("station_id", "nunique"),
                elevasi_min=("elevation_m", "min"),
                elevasi_max=("elevation_m", "max")
            )
            .reset_index()
        )

        elevation_summary["kelompok"] = (
            elevation_summary.apply(
                lambda row: (
                    f"{row['elevasi_min']:.0f}–"
                    f"{row['elevasi_max']:.0f} meter"
                ),
                axis=1
            )
        )

        elevation_summary = elevation_summary.sort_values(
            "elevasi_min"
        ).reset_index(drop=True)

        # Hubungkan setiap stasiun dengan label kelompok elevasinya
        label_mapping = dict(
            zip(
                elevation_summary["kelompok_elevasi"],
                elevation_summary["kelompok"]
            )
        )

        station_data["kelompok_elevasi_label"] = (
            station_data["kelompok_elevasi"].map(label_mapping)
        )

        highest_group = elevation_summary.loc[
            elevation_summary[
                "rata_rata_curah_hujan"
            ].idxmax()
        ]

        lowest_group = elevation_summary.loc[
            elevation_summary[
                "rata_rata_curah_hujan"
            ].idxmin()
        ]

        # -------------------------------------------------
        # RINGKASAN ANALISIS
        # -------------------------------------------------

        st.markdown("---")
        st.markdown("### Ringkasan Analisis")

        metric1, metric2, metric3 = st.columns(3)

        metric1.metric(
            "Jumlah Stasiun",
            f"{len(station_data):,}"
        )

        metric2.metric(
            "Korelasi Spearman",
            f"{rho:.3f}"
        )

        metric3.metric(
            "Kekuatan Hubungan",
            strength
        )

        st.markdown("---")

        # -------------------------------------------------
        # GRAFIK DAN PANEL INSIGHT
        # -------------------------------------------------

        chart_col, insight_col = st.columns(
            [1.8, 1],
            gap="large"
        )

        with chart_col:

            st.markdown(
                "### Perbandingan Curah Hujan Berdasarkan Elevasi"
            )

            fig_elevation = px.bar(
                elevation_summary,
                x="kelompok",
                y="rata_rata_curah_hujan",
                text="rata_rata_curah_hujan",
                color="rata_rata_curah_hujan",
                color_continuous_scale="Blues",
                custom_data=["jumlah_stasiun"],
                labels={
                    "kelompok": "Kelompok Elevasi Stasiun",
                    "rata_rata_curah_hujan":
                        "Rata-rata Curah Hujan (mm)"
                }
            )

            fig_elevation.update_traces(
                texttemplate="%{text:.1f} mm",
                textposition="outside",
                cliponaxis=False,
                hovertemplate=(
                    "<b>Kelompok Elevasi:</b> %{x}<br>"
                    "<b>Rata-rata Curah Hujan:</b> %{y:.1f} mm<br>"
                    "<b>Jumlah Stasiun:</b> %{customdata[0]}"
                    "<extra></extra>"
                )
            )

            fig_elevation.update_layout(
                template="plotly_white",
                font=dict(color="#1E293B", size=12),
                paper_bgcolor="#FFFFFF",
                plot_bgcolor="#FFFFFF",
                height=480,
                showlegend=False,
                coloraxis_showscale=False,
                margin=dict(l=65, r=40, t=45, b=65),

                xaxis=dict(
                    title=dict(
                        text="Kelompok Elevasi Stasiun",
                        font=dict(color="#1E293B", size=14)
                    ),
                    tickfont=dict(
                        color="#1E293B",
                        size=12
                    ),
                    showgrid=True,
                    gridcolor="#D5DCE5",
                    gridwidth=1,
                    showline=True,
                    linecolor="#64748B",
                    linewidth=1
                ),

                yaxis=dict(
                    title=dict(
                        text="Rata-rata Curah Hujan (mm)",
                        font=dict(color="#1E293B", size=14)
                    ),
                    tickfont=dict(
                        color="#1E293B",
                        size=12
                    ),
                    rangemode="tozero",
                    showgrid=True,
                    gridcolor="#D5DCE5",
                    gridwidth=1,
                    showline=True,
                    linecolor="#64748B",
                    linewidth=1,
                    zeroline=True,
                    zerolinecolor="#94A3B8"
                )
            )

            st.plotly_chart(
                fig_elevation,
                use_container_width=True
            )

            st.caption(
                "Setiap batang menunjukkan rata-rata curah hujan "
                "stasiun dalam kelompok elevasi tertentu."
            )

        with insight_col:

            st.markdown("### Insight Analisis")

            with st.container(border=True):

                st.markdown(
                    "#### Kelompok Elevasi dengan Curah Hujan Tertinggi"
                )

                st.markdown(
                    f"**{highest_group['kelompok']}**"
                )

                st.markdown(
                    f"### {highest_group['rata_rata_curah_hujan']:.1f} mm"
                )

                st.caption(
                    f"Berdasarkan "
                    f"{int(highest_group['jumlah_stasiun'])} "
                    "stasiun pengamatan."
                )

                st.divider()

                st.markdown(
                    "#### Kelompok Elevasi dengan Curah Hujan Terendah"
                )

                st.markdown(
                    f"**{lowest_group['kelompok']}**"
                )

                st.markdown(
                    f"### {lowest_group['rata_rata_curah_hujan']:.1f} mm"
                )

                st.caption(
                    f"Berdasarkan "
                    f"{int(lowest_group['jumlah_stasiun'])} "
                    "stasiun pengamatan."
                )

                st.divider()

                st.markdown("#### Hubungan Elevasi dan Curah Hujan")

                st.markdown(f"### {rho:.3f}")
                st.markdown(f"**{direction} — {strength}**")

                st.caption(
                    f"Nilai p: {p_value:.4f}. "
                    f"{significance} pada taraf signifikansi 5%."
                )

                st.divider()

                st.markdown("#### Interpretasi")

                st.write(explanation)

                if p_value < 0.05:
                    st.markdown(
                        "**Hasil:** Hubungan yang ditemukan "
                        "signifikan secara statistik."
                    )
                else:
                    st.markdown(
                        "**Hasil:** Belum ditemukan bukti statistik "
                        "yang cukup untuk menyatakan adanya hubungan "
                        "yang signifikan."
                    )

        # -------------------------------------------------
        # TABEL KELOMPOK ELEVASI
        # -------------------------------------------------

        st.markdown("---")
        st.markdown("### Rincian Kelompok Elevasi")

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
                "rata_rata_curah_hujan":
                    "Rata-rata Curah Hujan (mm)",
                "elevasi_min": "Elevasi Minimum (m)",
                "elevasi_max": "Elevasi Maksimum (m)"
            }
        )

        st.dataframe(
            summary_display.round(1),
            use_container_width=True,
            hide_index=True
        )

        # -------------------------------------------------
        # DAFTAR STASIUN BERDASARKAN KELOMPOK ELEVASI
        # -------------------------------------------------

        st.markdown("---")
        st.markdown("## Eksplorasi Stasiun Pengamatan")

        st.write(
            "Pilih kelompok elevasi untuk melihat stasiun "
            "pengamatan yang termasuk di dalamnya."
        )

        # Pilihan awal adalah kelompok dengan rata-rata tertinggi
        group_options = elevation_summary[
            "kelompok"
        ].tolist()

        highest_group_label = highest_group["kelompok"]

        default_index = group_options.index(
            highest_group_label
        )

        selected_group = st.selectbox(
            "Pilih Kelompok Elevasi",
            options=group_options,
            index=default_index,
            key="station_elevation_group"
        )

        # Filter stasiun sesuai kelompok yang dipilih
        selected_stations = station_data[
            station_data["kelompok_elevasi_label"] == selected_group
        ].copy()

        selected_stations = selected_stations.sort_values(
            "average_rainfall_mm",
            ascending=False
        ).reset_index(drop=True)

        selected_group_summary = elevation_summary[
            elevation_summary["kelompok"] == selected_group
        ].iloc[0]

        # Ringkasan kelompok yang dipilih
        st.markdown(
            f"### Stasiun pada kelompok elevasi {selected_group}"
        )

        info1, info2, info3 = st.columns(3)

        info1.metric(
            "Jumlah Stasiun",
            f"{len(selected_stations):,}"
        )

        info2.metric(
            "Rata-rata Curah Hujan",
            f"{selected_group_summary['rata_rata_curah_hujan']:.1f} mm"
        )

        info3.metric(
            "Rentang Elevasi",
            f"{selected_group_summary['elevasi_min']:.0f}–"
            f"{selected_group_summary['elevasi_max']:.0f} m"
        )

        # Format tabel stasiun
        station_display = selected_stations[
            [
                "station_id",
                "station_name",
                "district",
                "elevation_m",
                "average_rainfall_mm",
                "valid_months"
            ]
        ].copy()

        station_display.columns = [
            "ID Stasiun",
            "Nama Stasiun",
            "Kabupaten/Kota",
            "Elevasi (m)",
            "Rata-rata Curah Hujan (mm)",
            "Observasi Valid"
        ]

        station_display = station_display.round(
            {
                "Elevasi (m)": 1,
                "Rata-rata Curah Hujan (mm)": 1
            }
        )

        st.dataframe(
            station_display,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Daftar diurutkan dari rata-rata curah hujan tertinggi "
            "ke terendah. Rata-rata setiap stasiun dihitung dari "
            "observasi bulanan valid selama periode terpilih."
        )

        # -------------------------------------------------
        # INTERPRETASI DAFTAR STASIUN
        # -------------------------------------------------

        highest_station = selected_stations.iloc[0]

        st.markdown("### Temuan dari Stasiun Pengamatan")

        st.write(
            f"Pada kelompok elevasi **{selected_group}**, "
            f"stasiun dengan rata-rata curah hujan tertinggi "
            f"adalah **{highest_station['station_name']}** "
            f"di **{highest_station['district']}**, dengan "
            f"elevasi **{highest_station['elevation_m']:.1f} meter** "
            f"dan rata-rata curah hujan "
            f"**{highest_station['average_rainfall_mm']:.1f} mm**."
        )

        st.caption(
            "Temuan ini menggambarkan karakteristik stasiun "
            "pengamatan, bukan bukti bahwa elevasi secara langsung "
            "menyebabkan tingginya curah hujan."
        )

        # -------------------------------------------------
        # CATATAN METODOLOGI
        # -------------------------------------------------

        st.markdown("---")

        st.caption(
            f"Periode analisis: {start_year}–{end_year}. "
            f"Jumlah stasiun dianalisis: {len(station_data)}. "
            "Kelompok elevasi dibentuk berdasarkan kuartil "
            "distribusi elevasi stasiun. Korelasi Spearman "
            "menunjukkan hubungan statistik, bukan sebab-akibat."
        )



# =========================================================

# =========================================================
# PAGE 5: DETAIL STASIUN PENGAMATAN
# =========================================================

elif selected_page == "Detail Stasiun":

    st.markdown("## Detail Stasiun Pengamatan")
    st.write(
        "Jelajahi catatan curah hujan historis pada stasiun "
        "pengamatan tertentu di kabupaten/kota Jawa Barat."
    )

    station_source = (
        df[[
            "station_id", "station_name", "district",
            "elevation_m", "latitude", "longitude"
        ]]
        .drop_duplicates(subset=["station_id"])
        .dropna(subset=["station_id", "district"])
        .copy()
    )

    station_source["station_name"] = (
        station_source["station_name"]
        .fillna("Nama stasiun tidak tersedia")
        .astype(str)
    )

    station_source = station_source.sort_values(
        ["district", "station_name"]
    )

    # -----------------------------------------------------
    # FILTER STASIUN
    # -----------------------------------------------------

    st.markdown("### Pilih Stasiun Pengamatan")

    filter1, filter2 = st.columns(2)

    district_options = sorted(
        station_source["district"].unique().tolist()
    )

    with filter1:
        selected_district = st.selectbox(
            "Kabupaten/Kota",
            district_options,
            key="detail_district"
        )

    district_stations = station_source[
        station_source["district"] == selected_district
    ].copy()

    station_options = district_stations[
        "station_id"
    ].tolist()

    station_labels = {
        row["station_id"]: (
            f"{row['station_name']} (ID: {row['station_id']})"
        )
        for _, row in district_stations.iterrows()
    }

    with filter2:
        selected_station = st.selectbox(
            "Stasiun Pengamatan",
            station_options,
            format_func=lambda x: station_labels.get(
                x, str(x)
            ),
            key="detail_station"
        )

    # -----------------------------------------------------
    # FILTER WAKTU
    # -----------------------------------------------------

    month_names = {
        1: "Januari", 2: "Februari",
        3: "Maret", 4: "April",
        5: "Mei", 6: "Juni",
        7: "Juli", 8: "Agustus",
        9: "September", 10: "Oktober",
        11: "November", 12: "Desember"
    }

    available_years = sorted(
        df["year"].dropna().astype(int).unique().tolist()
    )

    time1, time2 = st.columns(2)

    with time1:
        selected_year = st.selectbox(
            "Tahun Pengamatan",
            available_years,
            index=(
                available_years.index(2025)
                if 2025 in available_years
                else len(available_years) - 1
            ),
            key="detail_year"
        )

    with time2:
        selected_month = st.selectbox(
            "Bulan Pengamatan",
            list(month_names.keys()),
            format_func=lambda x: month_names[x],
            key="detail_month"
        )

    # -----------------------------------------------------
    # PERSIAPAN DATA
    # -----------------------------------------------------

    station_info = district_stations[
        district_stations["station_id"] == selected_station
    ].iloc[0]

    station_history = df[
        df["station_id"] == selected_station
    ].copy().sort_values(["year", "month"])

    history_valid = station_history.dropna(
        subset=["rainfall_mm"]
    ).copy()

    selected_observation = station_history[
        (station_history["year"] == selected_year) &
        (station_history["month"] == selected_month)
    ]

    rainfall_value = None

    if not selected_observation.empty:
        rainfall_value = selected_observation.iloc[0][
            "rainfall_mm"
        ]

    # -----------------------------------------------------
    # INFORMASI STASIUN
    # -----------------------------------------------------

    st.markdown("---")
    st.markdown("### Informasi Stasiun")

    info1, info2, info3 = st.columns(3)

    info1.metric(
        "Nama Stasiun",
        str(station_info["station_name"])
    )

    elevation = station_info["elevation_m"]

    info2.metric(
        "Elevasi",
        f"{elevation:.1f} meter"
        if pd.notna(elevation)
        else "Tidak tersedia"
    )

    info3.metric(
        "Kabupaten/Kota",
        str(selected_district)
    )

    # -----------------------------------------------------
    # RINGKASAN STATISTIK
    # -----------------------------------------------------

    st.markdown("---")
    st.markdown("### Ringkasan Curah Hujan Stasiun")

    if not history_valid.empty:

        average_rainfall = history_valid[
            "rainfall_mm"
        ].mean()

        summary1, summary2, summary3 = st.columns(3)

        summary1.metric(
            "Rata-rata Curah Hujan",
            f"{average_rainfall:.1f} mm"
        )

        summary2.metric(
            "Curah Hujan Tertinggi",
            f"{history_valid['rainfall_mm'].max():.1f} mm"
        )

        summary3.metric(
            "Curah Hujan Terendah",
            f"{history_valid['rainfall_mm'].min():.1f} mm"
        )

    else:
        st.warning(
            "Belum terdapat observasi curah hujan valid "
            "untuk stasiun ini."
        )

    # -----------------------------------------------------
    # GRAFIK DAN INSIGHT
    # -----------------------------------------------------

    st.markdown("---")

    chart_col, insight_col = st.columns(
        [1.8, 1],
        gap="large"
    )

    with chart_col:

        st.markdown("### Riwayat Curah Hujan")

        if not history_valid.empty:

            history_valid["tanggal"] = pd.to_datetime({
                "year": history_valid["year"].astype(int),
                "month": history_valid["month"].astype(int),
                "day": 1
            })

            history_valid = history_valid.sort_values(
                "tanggal"
            )

            fig_history = px.line(
                history_valid,
                x="tanggal",
                y="rainfall_mm",
                markers=True,
                labels={
                    "tanggal": "Periode Pengamatan",
                    "rainfall_mm": "Curah Hujan (mm)"
                }
            )

            fig_history.update_traces(
                line=dict(
                    color="#1769AA",
                    width=3
                ),
                marker=dict(
                    size=7,
                    color="#1769AA",
                    line=dict(
                        color="#FFFFFF",
                        width=1
                    )
                ),
                hovertemplate=(
                    "<b>%{x|%B %Y}</b><br>"
                    "Curah hujan: %{y:.1f} mm"
                    "<extra></extra>"
                )
            )

            # Pengaturan sumbu dan gridlines
            fig_history.update_xaxes(
                showgrid=True,
                gridcolor="#CBD5E1",
                gridwidth=1,
                griddash="solid",
                showline=True,
                linecolor="#64748B",
                linewidth=1.5,
                ticks="outside",
                tickcolor="#64748B",
                tickwidth=1.5,
                tickfont=dict(
                    color="#334155",
                    size=11
                ),
                title_font=dict(
                    color="#1E293B"
                ),
                tickformat="%Y",
                dtick="M12",
                ticklabelmode="period",
                zeroline=False
            )

            fig_history.update_yaxes(
                showgrid=True,
                gridcolor="#CBD5E1",
                gridwidth=1,
                griddash="solid",
                showline=True,
                linecolor="#64748B",
                linewidth=1.5,
                ticks="outside",
                tickcolor="#64748B",
                tickwidth=1.5,
                tickfont=dict(
                    color="#334155",
                    size=11
                ),
                title_font=dict(
                    color="#1E293B"
                ),
                rangemode="tozero",
                zeroline=True,
                zerolinecolor="#94A3B8",
                zerolinewidth=1.5
            )

            fig_history.update_layout(
                template="plotly_white",
                paper_bgcolor="#FFFFFF",
                plot_bgcolor="#FFFFFF",

                # Warna teks utama grafik
                font=dict(
                    family="Arial, sans-serif",
                    color="#1E293B",
                    size=14
                ),

                height=500,

                margin=dict(
                    l=85,
                    r=35,
                    t=40,
                    b=85
                ),

                # Judul dan tampilan sumbu X
                xaxis=dict(
                    title=dict(
                        text="Tahun Pengamatan",
                        font=dict(
                            size=16,
                            color="#172B4D"
                        ),
                        standoff=18
                    ),
                    tickfont=dict(
                        size=13,
                        color="#172B4D"
                    ),
                    showticklabels=True,
                    showgrid=True,
                    gridcolor="#CBD5E1",
                    gridwidth=1,
                    showline=True,
                    linecolor="#64748B",
                    linewidth=1.5
                ),

                # Judul dan tampilan sumbu Y
                yaxis=dict(
                    title=dict(
                        text="Curah Hujan (mm)",
                        font=dict(
                            size=16,
                            color="#172B4D"
                        ),
                        standoff=18
                    ),
                    tickfont=dict(
                        size=13,
                        color="#172B4D"
                    ),
                    showticklabels=True,
                    showgrid=True,
                    gridcolor="#CBD5E1",
                    gridwidth=1,
                    showline=True,
                    linecolor="#64748B",
                    linewidth=1.5,
                    rangemode="tozero"
                ),

                hoverlabel=dict(
                    bgcolor="#FFFFFF",
                    font_color="#172B4D",
                    bordercolor="#CBD5E1",
                    font_size=13
                )
            )

            st.plotly_chart(
                fig_history,
                use_container_width=True
            )

            st.caption(
                "Garis horizontal menunjukkan skala curah hujan "
                "dalam milimeter, sedangkan garis vertikal "
                "menunjukkan tahun pengamatan. Arahkan kursor "
                "ke titik untuk melihat nilai setiap bulan."
            )

        else:
            st.info(
                "Grafik belum dapat ditampilkan karena "
                "tidak ada data curah hujan valid."
            )

    with insight_col:

        st.markdown("### Insight Analisis")

        with st.container(border=True):

            st.markdown("#### Pengamatan Terpilih")
            st.markdown(
                f"**{month_names[selected_month]} {selected_year}**"
            )

            if rainfall_value is not None and pd.notna(
                rainfall_value
            ):
                st.markdown(f"### {rainfall_value:.1f} mm")
                st.write(
                    "Terdapat catatan curah hujan valid "
                    "pada periode yang dipilih."
                )
            else:
                st.markdown("### Tidak tersedia")
                st.write(
                    "Tidak ditemukan observasi valid. "
                    "Nilai kosong tidak dianggap sebagai 0 mm."
                )

            st.divider()

            st.markdown("#### Rata-rata Historis")

            if not history_valid.empty:
                st.markdown(f"### {average_rainfall:.1f} mm")
                st.caption(
                    f"Berdasarkan {len(history_valid)} "
                    "observasi bulanan valid."
                )
            else:
                st.write("Data tidak tersedia.")

            st.divider()

            st.markdown("#### Curah Hujan Tertinggi")

            if not history_valid.empty:
                highest_row = history_valid.loc[
                    history_valid["rainfall_mm"].idxmax()
                ]

                st.markdown(
                    f"**{month_names[int(highest_row['month'])]} "
                    f"{int(highest_row['year'])}**"
                )
                st.markdown(
                    f"### {highest_row['rainfall_mm']:.1f} mm"
                )
            else:
                st.write("Data tidak tersedia.")

            st.divider()

            st.markdown("#### Curah Hujan Terendah")

            if not history_valid.empty:
                lowest_row = history_valid.loc[
                    history_valid["rainfall_mm"].idxmin()
                ]

                st.markdown(
                    f"**{month_names[int(lowest_row['month'])]} "
                    f"{int(lowest_row['year'])}**"
                )
                st.markdown(
                    f"### {lowest_row['rainfall_mm']:.1f} mm"
                )
            else:
                st.write("Data tidak tersedia.")

            st.divider()

            st.markdown("#### Interpretasi")

            if not history_valid.empty:

                if rainfall_value is not None and pd.notna(
                    rainfall_value
                ):

                    if rainfall_value > average_rainfall:
                        interpretation = (
                            "Curah hujan pada periode terpilih "
                            "berada di atas rata-rata historis "
                            "stasiun ini."
                        )
                    elif rainfall_value < average_rainfall:
                        interpretation = (
                            "Curah hujan pada periode terpilih "
                            "berada di bawah rata-rata historis "
                            "stasiun ini."
                        )
                    else:
                        interpretation = (
                            "Curah hujan pada periode terpilih "
                            "sama dengan rata-rata historis "
                            "stasiun ini."
                        )

                else:
                    interpretation = (
                        "Perbandingan belum dapat dilakukan "
                        "karena data periode terpilih tidak tersedia."
                    )

                st.write(interpretation)

            else:
                st.write(
                    "Belum cukup data untuk menyusun interpretasi."
                )

    # -----------------------------------------------------
    # TABEL RIWAYAT PENGAMATAN
    # -----------------------------------------------------

    st.markdown("---")
    st.markdown("### Tabel Riwayat Pengamatan")

    table_data = station_history[
        ["year", "month", "rainfall_mm"]
    ].copy()

    table_data["Bulan"] = (
        table_data["month"].map(month_names)
    )

    table_data = table_data.rename(
        columns={
            "year": "Tahun",
            "rainfall_mm": "Curah Hujan (mm)"
        }
    )

    table_data = table_data[
        ["Tahun", "Bulan", "Curah Hujan (mm)"]
    ]

    table_data["Curah Hujan (mm)"] = (
        table_data["Curah Hujan (mm)"].round(1)
    )

    st.dataframe(
        table_data,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Sumber data: SACA&D. Data kosong menunjukkan tidak "
        "ada observasi valid, bukan curah hujan sebesar 0 mm."
    )


# West Java Rainfall Explorer

An interactive data visualization application for exploring historical monthly rainfall patterns across districts and cities in West Java, Indonesia, from 2021 to 2025.

## Project Overview

West Java Rainfall Explorer is developed to help environmental analysts explore historical rainfall characteristics across West Java.

The application provides interactive visualizations to compare rainfall between regions, examine monthly rainfall trends, explore the relationship between station elevation and rainfall, and inspect individual weather station observations.

This application is an exploratory analysis tool. It does not replace official meteorological forecasts or comprehensive environmental assessments.

## Target Users

Environmental analysts working at district and city Environmental Agencies (Dinas Lingkungan Hidup / DLH).

## Research Questions

The application helps users answer five questions:

1. Which district or city in West Java has the highest average rainfall during 2021–2025?
2. How does average rainfall compare between two selected districts or cities?
3. How does the monthly rainfall pattern change in a selected district or city?
4. What is the relationship between weather station elevation and average rainfall?
5. What rainfall was recorded at a selected station in a particular month and year?

## Application Features

### 1. Overview
Provides general rainfall statistics, a regional map, and a ranking of districts and cities.

### 2. Regional Comparison
Allows users to compare average rainfall between two selected regions over a chosen period.

### 3. Monthly Rainfall Trends
Displays monthly rainfall patterns for a selected district or city.

### 4. Elevation Relationship
Explores the relationship between station elevation and average rainfall using Spearman correlation and a grouped bar chart.

### 5. Station Details
Allows users to inspect rainfall observations by district, station, month, and year.

## Dataset

Rainfall data source: South and Southeast Asian Climate Assessment & Dataset (SACA&D).

- Geographic coverage: West Java, Indonesia.
- Observation period: 2021–2025.
- Selected stations: 445.
- Monthly records: 26,700.
- Valid rainfall observations: 24,296.
- Data completeness: approximately 91%.

## Data Processing

1. Extracted monthly precipitation records from SACA&D source files.
2. Selected observation stations located in West Java.
3. Converted precipitation values into millimeters using the source unit conversion factor.
4. Converted the missing-value code (-999999) into missing values.
5. Selected stations with at least 48 valid monthly observations.
6. Combined rainfall records with station metadata.
7. Validated station identifiers, duplicate records, and missing observations.

Missing rainfall observations are not treated as zero rainfall.

Regional averages are calculated from station-level averages. They are not spatially interpolated estimates of rainfall across entire administrative areas.

## Technologies

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- SciPy
- Google Colab
- Git and GitHub

## Project Structure

```text
West-Java-Rainfall-Explorer/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── data/
    ├── west_java_boundary.geojson
    ├── west_java_rainfall_corrected_2021_2025.csv
    ├── west_java_station_completeness_2021_2025.csv
    └── west_java_station_metadata.csv
  
Installation and Usage
1. Clone the repository
git clone https://github.com/dewaputufajar308/West-Java-Rainfall-Explorer.git
cd West-Java-Rainfall-Explorer


2. Install dependencies
pip install -r requirements.txt


3. Run the application
streamlit run app.py


The application will be available at http://localhost:8501.
Limitations
- Analysis is limited to selected stations with sufficient data availability.
- Station distribution varies across districts and cities.
- Some administrative areas may have no selected observation stations.
- Regional averages represent available station observations, not complete area-wide rainfall estimates.
- Correlation does not establish causation.
- The application analyzes historical observations and does not provide rainfall forecasts.
Data Source and Acknowledgment
Rainfall data: South and Southeast Asian Climate Assessment & Dataset (SACA&D).

Administrative boundary data: Indonesian administrative boundary data used for regional visualization.

This project is developed for academic purposes as part of a Data Visualization course.
Author
Dewa Putu Fajar Wijayakusuma

West Java Rainfall Explorer | 2021–2025

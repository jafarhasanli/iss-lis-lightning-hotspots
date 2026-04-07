# ISS LIS Lightning Hotspots on Earth

Research-oriented Python project for analyzing global lightning activity using **ISS Lightning Imaging Sensor (LIS)** data. This work focuses on identifying major lightning hotspots on Earth, recalculating hotspot frequencies, estimating **Flash Rate Density (FRD)**, analyzing temporal patterns, and comparing ISS-era observations with earlier **TRMM-LIS / OTD** climatology studies.

## Overview

Lightning hotspots are geographic regions with exceptionally high lightning flash frequency, such as **Lake Maracaibo** in Venezuela and parts of the **Congo Basin** in Central Africa. This project revisits the topic using newer lightning observations from the **International Space Station Lightning Imaging Sensor (ISS LIS)** and compares the results with earlier landmark studies.

The project was completed as part of the **Data Science Computer Lab** course, which was conducted in a research-oriented format. The work involved data acquisition, data conversion, preprocessing, hotspot analysis, temporal analysis, geospatial visualization, and literature-based comparison.

## Academic Context

- **Course:** Data Science Computer Lab
- **Type:** Research-oriented academic project
- **Institution:** Eötvös Loránd University
- **Author:** Jafar Hasanli
- **Final Grade:** Excellent

## Research Goal

The main objective of this project is to analyze global lightning hotspot distributions using **ISS LIS** data and compare them with previously published climatologies, especially:

- Albrecht et al. (2016), which identified global lightning hotspots using **TRMM LIS** observations
- Cecil et al. (2012), which described the gridded lightning climatology from **TRMM-LIS and OTD**

This project aims to:

- process ISS LIS lightning records,
- recalculate lightning hotspot frequencies,
- estimate flash rate density for selected hotspots,
- analyze monthly, seasonal, and yearly lightning patterns,
- visualize hotspot distributions on maps,
- compare newer ISS-based results with earlier TRMM-era reference values.

## Project Objectives

- Download and process ISS LIS lightning data from NASA Earthdata / GHRC
- Extract relevant event-level information such as latitude, longitude, amplitude, and timestamp
- Recalculate lightning hotspot frequencies in geographic bins
- Analyze temporal lightning patterns by month, season, and year
- Estimate Flash Rate Density (FRD) for major lightning hotspots
- Compare ISS-derived hotspot statistics with TRMM reference values from the literature
- Create static and interactive visualizations of lightning hotspot distributions

## Data Source

This project uses **ISS Lightning Imaging Sensor (ISS LIS)** data obtained from the **NASA EOSDIS Global Hydrology Resource Center (GHRC)**.

Data source:
- NASA Earthdata / GHRC ISS LIS data portal

The original project context also referenced:
- **Provisional Science Data**
- **Provisional Backgrounds**
- HDF / NetCDF-based lightning products

Because the dataset is large and access-controlled, the full processed dataset is **not included** in this repository.

## Reference Papers

This work was primarily inspired by and compared against the following studies:

1. **Albrecht, R. I., Goodman, S. J., Buechler, D. E., Blakeslee, R. J., & Christian, H. J. (2016)**  
   *Where are the lightning hotspots on Earth?*  
   Bulletin of the American Meteorological Society

2. **Cecil, D. J., Buechler, D. E., & Blakeslee, R. J. (2012)**  
   *Gridded lightning climatology from TRMM-LIS and OTD: Dataset description*  
   Atmospheric Research

These papers were used as academic references for hotspot interpretation, FRD comparison, and overall methodology framing.

## Methodology

The workflow of the project consists of several steps:

### 1. Data Acquisition
ISS LIS data files were downloaded from NASA Earthdata / GHRC using a scripted download workflow.

### 2. Data Conversion and Cleaning
The raw `.nc` and `.hdf` files were parsed to extract:
- latitude
- longitude
- amplitude
- timestamp

The extracted records were then consolidated into a processed CSV dataset for downstream analysis.

### 3. Hotspot Frequency Recalculation
Lightning events were grouped into **1-degree geographic bins** using latitude and longitude. The number of events per bin was counted to identify high-frequency lightning regions.

### 4. Temporal Analysis
The processed dataset was used to analyze:
- monthly lightning counts
- seasonal lightning counts
- yearly lightning counts

### 5. Flash Rate Density (FRD) Analysis
FRD values were estimated around selected hotspot coordinates and compared to historical TRMM-based reference values from the literature.

### 6. Visualization
The project includes:
- static plots for temporal trends
- geographic hotspot maps
- FRD comparison charts
- interactive map visualization using Folium

## Repository Structure

```
└───iss-lis-lightning-hotspots
    │   .gitignore
    │   Download_from_earth_data.sh
    │   README.md
    │   requirements.txt
    │
    ├───images
    │       compare_line.jpeg
    │       csvphoto.png
    │       interactive_hotspots_map.html
    │       map.png
    │       mounthly.png
    │       recal.png
    │       seasonly.jpeg
    │       TRMM_compare.jpeg
    │       Yearly.jpeg
    │
    ├───naturalearth
    │   └───ne_110m_admin_0_countries
    │           ne_110m_admin_0_countries.cpg
    │           ne_110m_admin_0_countries.dbf
    │           ne_110m_admin_0_countries.prj
    │           ne_110m_admin_0_countries.README.html
    │           ne_110m_admin_0_countries.shp
    │           ne_110m_admin_0_countries.shx
    │           ne_110m_admin_0_countries.VERSION.txt
    │
    ├───report
    │       Lightning_Hotspots_on_Earth_Analysis.pdf
    │
    ├───results
    │       frd_comparison_analysis.csv
    │       frd_output.txt
    │
    └───scripts
            Analyze_FRD_Data.py
            Conduct_Data_Analysis.py
            FRD_calculation.py
            Interactive_map.py
            lightning_analysis.py
            load_data.py
            Visualize.py
```

> Note: The full processed lightning dataset is not included in this repository due to its large size.

## Main Scripts

### `load_data.py`

Reads `.nc` and `.hdf` ISS LIS files, extracts lightning event fields, and writes a processed CSV file with timestamps.

### `Conduct_Data_Analysis.py`

Performs monthly, seasonal, and yearly analysis of lightning event counts.

### `FRD_calculation.py`

Calculates Flash Rate Density (FRD) values for selected lightning hotspots using ISS data.

### `Analyze_FRD_Data.py`

Compares calculated ISS FRD values with TRMM reference values and visualizes the differences.

### `Visualize.py`

Plots major lightning hotspots geographically using world map shapefiles.

### `Interactive_map.py`

Builds an interactive map for hotspot exploration using Folium heatmaps and layered visualization.

### `lightning_analysis.py`

Contains additional project-specific analysis logic and helper functionality.

## Installation

Clone the repository:

```
git clone https://github.com/jafarhasanli/iss-lis-lightning-hotspots.git
cd iss-lis-lightning-hotspots
```

Install dependencies:

```
pip install -r requirements.txt
```

## Required Python Libraries

This project uses the following libraries:

* pandas
* numpy
* matplotlib
* folium
* h5py
* netCDF4
* geopandas
* shapely
* tqdm

Depending on your environment, geospatial libraries such as `geopandas` may require additional system dependencies.

## How to Run

### 1. Process the raw ISS LIS data

```
python scripts/load_data.py
```

### 2. Run temporal analysis

```
python scripts/Conduct_Data_Analysis.py
```

### 3. Calculate Flash Rate Density (FRD)

```
python scripts/FRD_calculation.py
```

### 4. Compare ISS FRD with TRMM reference values

```
python scripts/Analyze_FRD_Data.py
```

### 5. Visualize hotspot locations

```
python scripts/Visualize.py
```

### 6. Generate interactive hotspot map

```
python scripts/Interactive_map.py
```

## Example Outputs

The project produces several types of outputs:

* processed lightning event dataset
* recalculated hotspot frequency tables
* monthly lightning trend plots
* seasonal lightning distribution plots
* yearly lightning activity summaries
* geographic hotspot maps
* FRD comparison charts
* interactive hotspot map in HTML format

## Key Analysis Components

### Hotspot Frequency Analysis

The project bins lightning events into one-degree latitude/longitude intervals and calculates the number of flashes in each bin.

### Temporal Pattern Analysis

The dataset is analyzed to explore:

* which months show stronger lightning activity,
* seasonal shifts in lightning occurrence,
* annual changes in total event counts.

### FRD Comparison

Selected hotspot coordinates are used to estimate FRD and compare them to published TRMM-era values. This helps evaluate whether hotspot intensity patterns remain similar or appear to shift in the ISS observation period.

## Scientific Relevance

Lightning hotspot analysis is important in:

* atmospheric science,
* climatology,
* severe weather research,
* disaster preparedness,
* remote sensing,
* environmental monitoring.

Since ISS LIS data extends lightning observations into a newer period, this kind of reanalysis is valuable for tracking whether global lightning hotspot patterns have remained stable or changed over time.

## Limitations

This repository has several important limitations:

* The ISS LIS data used in this project are provisional products.
* The full dataset is not included because of storage size limitations.
* Reproduction requires access to NASA Earthdata / GHRC data.
* Some scripts may require local path adjustment depending on your machine.
* The FRD estimation logic in this academic project is simplified and can be improved with more precise geodesic distance calculations and normalization methods.
* Results should be interpreted as part of an academic research exercise rather than an operational climatology product.

## Future Improvements

Potential future improvements include:

* refactoring the scripts into a cleaner modular pipeline,
* replacing hardcoded local paths with config-based path handling,
* adding notebook-based reproducible walkthroughs,
* improving FRD calculation with geodesic distance methods,
* adding automated figure export,
* supporting larger-scale batch processing,
* extending comparison with newer ISS LIS updates.

## Why This Project Matters for My Portfolio

This project demonstrates practical experience in:

* scientific data processing
* remote sensing data analysis
* geospatial visualization
* climatology-oriented research workflows
* Python-based research scripting
* literature-based comparison of empirical results

It reflects my interest in combining **data science**, **research methodology**, and **real-world scientific datasets** in a structured analytical workflow.

## Author

**Jafar Hasanli**
Computer Science student at Eötvös Loránd University
Budapest, Hungary

## License

This repository is intended for academic and portfolio purposes.

If you plan to reuse or extend this work, please cite the original scientific references and respect NASA Earthdata usage rules for the underlying datasets.

## References

* Albrecht, R. I., Goodman, S. J., Buechler, D. E., Blakeslee, R. J., & Christian, H. J. (2016). *Where are the lightning hotspots on Earth?* Bulletin of the American Meteorological Society.
* Cecil, D. J., Buechler, D. E., & Blakeslee, R. J. (2012). *Gridded lightning climatology from TRMM-LIS and OTD: Dataset description*. Atmospheric Research.
* NASA Earthdata
* NASA EOSDIS Global Hydrology Resource Center (GHRC)
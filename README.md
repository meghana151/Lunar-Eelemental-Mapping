
# XRF Analysis

Welcome to the **XRF Analysis** repository. This project aims to facilitate the analysis of X-ray fluorescence (XRF) data for high-resolution elemental mapping of the lunar surface. Using data from the CLASS instrument onboard the Chandrayaan-2 orbiter, this project provides tools and scripts to preprocess, analyze, and visualize XRF data effectively.

## Table of Contents
- [Introduction](#introduction)
- [Features](#features)
- [Data Sources](#data-sources)
- [Installation](#installation)
- [Tasks Visualization](#tasksinstallation)
- [Functions Usage](#usage)
- [Project Structure](#project-structure)

## Introduction

X-ray fluorescence (XRF) is a non-destructive analytical technique used to determine the elemental composition of materials. This project focuses on analyzing XRF data from the lunar surface, collected by the Chandrayaan-2 orbiter, to obatin ratios from elemental abundances and generate high-resolution elemental maps.

## Features

- **Data Processing**: Tools to clean and preprocess raw XRF data, including background subtraction and noise filtering.
- **Spectral Analysis**: Automated identification of peaks in the XRF spectrum, fitting Gaussian curves for precise elemental detection.
- **Quantitative Analysis**: Calculation of elemental ratios (e.g., Al/Si, Mg/Si) from detected spectral lines.
- **Visualization**: Generate plots of XRF spectra, maps of elemental distributions on the lunar surface.
- **Data Export**: Options to save processed data and results in various formats (CSV, PNG).

## Data Sources

This project utilizes multiple datasets:
- **CLASS Data**: XRF spectra collected by the CLASS instrument, available in FITS format.
- **XSM Data**: Solar X-ray spectra from the X-ray Solar Monitor for accurate flux calculations.
- **GOES Data**: Solar activity data from the Geostationary Operational Environmental Satellite for background calibration.

## Installation

To set up the project locally:

1. Clone the repository:
   ```bash
   unzip XRF-Analysis
   cd XRF-Analysis
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv env
   source env/bin/activate
   pip install -r requirements.txt
   ```

3. Ensure you have the necessary libraries for handling FITS files:
   ```bash
   pip install astropy matplotlib numpy pandas scipy

   ```

4. Add the data in the directory 'cla/data/calibrated/'. The year wise data can be kept in this directory to load files.

## Tasks Visualization

Background.ipynb contains the logic to generate background data. Currently the background is generated from GOES data in the nightside with low solar flare intensity. We are working to generate background from data around high solar flare intensity time for better comparison.

main.ipynb contains logic to generate xrf line intensities and to detect elements from background subtracted, effective area reduced and noise eliminated data. 

## 

## Functions Usage

1. **Data Preprocessing**:
   - Run `preprocess.py` to clean raw FITS files and extract relevant spectral data:
     ```bash
     python utils/preprocess.py --input path/to/data --output path/to/output.csv
     ```

2. **Spectral Analysis**:
   - Use `spectral_analysis.py` to detect peaks and calculate elemental ratios:
     ```bash
     python utils/spectral_analysis.py --input path/to/data
     ```

3. **Visualization**:
   - Generate XRF spectra plots using `spectrum_plot.py`:
     ```bash
     python utils/spectrum_plot.py --input path/to/data
     ```

   - Plot elemental maps using `map_plot.py`:
     ```bash
     python map_plot.py
     ```

   - To show the xrf line plot with detected elements, put show = True in utils/spectral_analysis.py
     
   - To see the gif for one complete day, run the utils/generate_gif.py with relevant data

## Project Structure

```
XRF-Analysis/
├── Catalogue/
│   ├── Catalogue_2022.csv            # Catalogue of XRF data for the year 2022
│   ├── Catalogue_2023.csv            # Catalogue of XRF data for the year 2023
├── Mapping/
│   ├── moon_map_Al_Si.jpg            # Elemental map of Al/Si ratio
│   ├── moon_map_Ca_Si.jpg            # Elemental map of Ca/Si ratio
│   ├── moon_map_Cr_Si.jpg            # Elemental map of Cr/Si ratio
│   ├── moon_map_Mg_Si.jpg            # Elemental map of Mg/Si ratio
│   ├── moon_map_Mn_Si.jpg            # Elemental map of Mn/Si ratio
│   ├── moon_map_Ti_Si.jpg            # Elemental map of Ti/Si ratio
├── utils/
│   ├── class_arf_v1.arf              # Auxiliary response file for CLASS instrument
│   ├── filter.py                     # Data preprocessing script
│   ├── generate_gif.py               # Script to generate GIF animations
│   ├── get_header.py                 # Script to extract metadata from FITS files
│   ├── spectral_analysis.py          # Spectral analysis and peak detection
│   ├── spectrum_plot.py              # Visualization of XRF spectra
├── main.ipynb                        # Main Jupyter notebook for analysis
├── background.ipynb                  # Jupyter notebook for background analysis
├── background_allevents1.fits        # FITS file containing background data
├── final_csv_code.py                 # Script to generate final CSV files
├── plotter.ipynb                     # Jupyter notebook for plotting results
├── README.md                         # Project documentation
└── requirements.txt                  # List of project dependencies
└── ssc_calc_prototype.ipynb          # Jupyter notebook for the scattered solar component
```

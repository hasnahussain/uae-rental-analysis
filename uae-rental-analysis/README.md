# 🏠 UAE Rental Market Analysis 2023–2025

> A data analytics project exploring rental price patterns across the UAE's five major emirates — Dubai, Abu Dhabi, Sharjah, Ajman, and Ras Al Khaimah.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-purple?logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-Visualization-teal)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

---

## 📌 Project Overview

This project performs an end-to-end exploratory data analysis (EDA) of the UAE residential rental market using a dataset of **1,500 property listings** simulated from real benchmark figures published by:

- 🏛️ Dubai Land Department (DLD)
- 📊 Property Finder Market Watch 2025
- 🌍 Global Property Guide UAE 2025
- 📰 Gulf News Real Estate Reports Q1 2025

The goal is to uncover pricing patterns, affordability gaps, furnishing premiums, and year-on-year rent trends — the kind of analysis relevant to tenants, landlords, real estate investors, and policymakers in the region.

---

## 🔍 Key Questions Answered

1. How do rents differ across UAE's five major emirates?
2. Which property type offers the best value per sq ft?
3. What premium do furnished apartments command?
4. Which Dubai neighbourhoods are the most expensive?
5. How have rents trended from 2023 to 2025?
6. What is the relationship between property size and rent?

---

## 📊 Visualisations

| Chart | Description |
|---|---|
| `01_heatmap_rent_emirate_type.png` | Median annual rent heatmap: Emirate × Property Type |
| `02_rent_distribution.png` | Monthly rent distribution per emirate |
| `03_dubai_rent_per_sqft.png` | Top 10 Dubai neighbourhoods by rent/sq ft |
| `04_furnishing_premium.png` | Furnished vs unfurnished rent comparison |
| `05_yoy_trend.png` | Year-on-year rent trend 2023–2025 |
| `06_size_vs_rent_scatter.png` | Property size vs annual rent with regression line |
| `07_listing_mix.png` | Listing share by emirate and property type |

---

## 💡 Key Findings

- **Dubai is 2–3× more expensive** than Ajman/RAK across all property types
- **Palm Jumeirah & DIFC** command the highest rent per sq ft in Dubai
- **Furnished apartments carry a ~15% premium** over unfurnished equivalents
- **Rents rose consistently 2023→2025** in Dubai and Abu Dhabi, in line with DLD reports showing 30% transaction value growth in Q1 2025
- **Strong positive correlation (r ≈ 0.78)** between property size and annual rent
- **Studios dominate supply** (~22% of listings), driven by investor demand and affordability
- **Ajman & Sharjah** remain the most affordable options — 60–70% cheaper than Dubai

---

## 🗂️ Project Structure

```
uae-rental-analysis/
│
├── data/
│   ├── uae_rental_data.csv        # Main dataset (1,500 listings)
│   ├── summary_stats.csv          # Aggregated stats by emirate
│   └── generate_dataset.py        # Dataset generation script
│
├── images/                        # All generated charts (PNG)
│   ├── 01_heatmap_rent_emirate_type.png
│   ├── 02_rent_distribution.png
│   ├── 03_dubai_rent_per_sqft.png
│   ├── 04_furnishing_premium.png
│   ├── 05_yoy_trend.png
│   ├── 06_size_vs_rent_scatter.png
│   └── 07_listing_mix.png
│
├── UAE_Rental_Market_Analysis.ipynb   # Main Jupyter Notebook
├── analysis.py                        # Standalone Python script
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Run

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/uae-rental-analysis.git
cd uae-rental-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run analysis (generates all charts)
python analysis.py

# OR open the Jupyter Notebook
jupyter notebook UAE_Rental_Market_Analysis.ipynb
```

---

## 📦 Requirements

```
pandas>=2.0
numpy>=1.24
matplotlib>=3.7
seaborn>=0.12
jupyter
```

---

## 📋 Dataset Schema

| Column | Type | Description |
|---|---|---|
| `Emirate` | str | One of 5 UAE emirates |
| `Area` | str | Neighbourhood/community name |
| `Property_Type` | str | Studio / 1BR / 2BR / 3BR / Villa |
| `Bedrooms` | int | Number of bedrooms |
| `Bathrooms` | int | Number of bathrooms |
| `Size_SqFt` | int | Property size in square feet |
| `Furnishing` | str | Furnished / Semi-Furnished / Unfurnished |
| `Annual_Rent_AED` | int | Annual rent in UAE Dirhams |
| `Monthly_Rent_AED` | int | Monthly equivalent rent |
| `Rent_Per_SqFt_AED` | float | Annual rent ÷ size |
| `Cheques_Per_Year` | int | Payment schedule (1/2/4/12) |
| `Amenities_Score` | int | Amenities quality score (1–10) |
| `Year_Listed` | int | Year of listing (2023–2025) |

---

## 🔮 Future Work

- [ ] Scrape live data from Bayut.com or Dubizzle using BeautifulSoup/Selenium
- [ ] Build an interactive Power BI / Tableau dashboard
- [ ] Add geospatial visualisation using Folium
- [ ] Develop a rent prediction model using regression / Random Forest
- [ ] Integrate DLD's open transaction API for real-time data

---

## 👤 Author

Hasna Hussain
📍 UAE | 📧 hasnahussain217@gmail.com.com  
🔗 [LinkedIn](www.linkedin.com/in/hasna-hussain-29a631221) | [GitHub](https://github.com/hasnahussain)

---

## 📜 Data Disclaimer

This dataset was synthetically generated to reflect real UAE market benchmarks as of 2025. It is intended for educational and portfolio purposes only. For investment decisions, always consult official sources such as the Dubai Land Department or Abu Dhabi Real Estate Centre.

---

*⭐ If you found this project useful, give it a star!*

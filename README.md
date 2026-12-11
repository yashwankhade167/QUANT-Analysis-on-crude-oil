# 🛢️ India's Crude Oil Import Intelligence (2019–2025)

**An end-to-end data analytics project on how much India pays for crude oil, who it buys from, and what it's likely to pay in 2026–2027.**

Python · Pandas · DuckDB (SQL) · Plotly · Matplotlib · Statsmodels · Streamlit

---

## 📌 Overview

India imports most of the crude oil it consumes, so its import bill affects the trade deficit, the rupee and inflation. This project analyses **HS 2709 (crude petroleum oils)** imports across **70 partner countries from 2019 to 2025**, combined with **Brent, Dubai and WTI benchmarks** and **USD/INR exchange rates**, then forecasts 2026–2027.

It answers four questions:

1. **Where does India buy its crude?** How has the supplier mix shifted, and how concentrated is it?
2. **How much does India pay?** What explains the swings in the import bill: price, volume or currency?
3. **What will 2026–2027 look like statistically?** A backtested time-series forecast with uncertainty bands, not just assumptions.
4. **What if oil prices move sharply?** Three scenario projections (low, baseline, geopolitical shock).

---

## 🔑 Key Findings (2019–2025)

| Metric | Result |
|---|---|
| Cumulative import bill (2019–2025) | **$867.23B** over **1,614 MMT** |
| Annual bill, 2019 → 2025 | $101.95B → **$138.86B** (**5.28% CAGR**) |
| Annual volume, 2019 → 2025 | 220.1 → **263.0 MMT** (**3.01% CAGR**) |
| Russia's share of imports | **1.43% (2019) → 37.26% (2024 peak) → 32.68% (2025)** |
| Top-5 supplier share | 65.67% (2019) → 83.40% (2024) → 81.98% (2025) |
| Supplier concentration (HHI) | 1,151 (2019) → 2,099 (2024) → 1,793 (2025) |
| USD/INR | 70.38 → 87.15, lifting the rupee bill from ₹71.75 to **₹121.01 lakh crore** |

**Highlights**
- **Russia displaced traditional suppliers.** Nigeria (−6.2 pp), Saudi Arabia (−5.6 pp), Venezuela (−5.1 pp), Mexico (−3.2 pp) and Iraq (−2.9 pp) lost the most share.
- **Price, not volume, drove the big swings.** The 2020 drop (−$37.4B) and the 2022 surge (+$67.1B) came mainly from unit-price changes. In 2025 softer prices let India import 8.8% more volume while spending 1.9% less in USD.
- **The rupee amplified the bill.** USD/INR depreciation raised the INR bill faster than the USD bill.
- **The Russian discount is not statistically significant.** Russian crude averaged $79.17/bbl against $91.52/bbl for other major suppliers in 2022–2025, but Welch's *t*-test gives p = 0.175, so the gap can't be called conclusive.

---

## 🔮 2026–2027 Forecast

Two complementary forecasting approaches are included.

### A. Statistical forecast (Holt's exponential smoothing + Monte Carlo)

Backtested on 2019–2024 → tested against the actual 2025 figures, then projected forward with an **80% confidence band (P10–P90)** from a 10,000-run Monte Carlo simulation.

| Year | Predicted Bill (P50) | 80% Range (P10–P90) | Predicted Volume (MMT) | Predicted INR Bill (P50) |
|---|---|---|---|---|
| 2026 | **$181.95B** | $146.5B – $220.9B | 266.7 (235.8–297.4) | ₹171.17L Cr |
| 2027 | **$171.51B** | $79.7B – $272.6B | 275.4 (230.3–320.0) | ₹166.86L Cr |

Supplier shares are projected the same way (damped momentum on the 2022–2025 post-realignment regime): Russia is expected to hold **~32–33%** of supply through 2027, with the top-5 share and HHI roughly stable (~82%, ~1,750).

### B. Scenario projections (Brent price assumptions)

| Scenario | Brent ($/bbl) | 2026 Bill | 2027 Bill |
|---|---|---|---|
| Low Price / Soft Demand | $65 | $128.6B | $131.2B |
| Baseline Trend | $80 | $159.7B | $164.5B |
| High Geopolitical Shock | $100 | $200.3B | $207.3B |

The statistical P50 sits above the Baseline scenario, reflecting both higher assumed Brent in the forecast period and the model's own momentum and volatility carried over from 2022–2025.

---

## 🧰 What's Inside

- **Data pipeline.** Reads seven yearly WITS/UN Comtrade extracts, cleans partner names, standardises quantity units to metric tonnes and estimates barrels.
- **SQL analytics.** Analytical queries in DuckDB covering annual expenditure, YoY growth, Russia's trajectory and supplier rankings.
- **Concentration metrics.** Market share, **CR5** and the **Herfindahl–Hirschman Index (HHI)**.
- **Price–volume decomposition.** Splits each year's change in the bill into volume, price and interaction effects.
- **Benchmark and FX analysis.** Compares India's weighted unit value with Brent and Dubai, and measures the currency effect.
- **Statistical forecasting.** Holt's exponential smoothing, backtested on a 2019–2024/2025 train-test split, plus a 10,000-run Monte Carlo simulation for uncertainty bands.
- **Scenario projections.** Three Brent-price cases for 2026–2027.
- **Interactive Streamlit app** with four analytical modules, plus standalone HTML dashboards for both the historical analysis and the 2026–2027 predictions.
- **Report and presentation.** A written research report (`.docx` / `.md`) and a slide deck.

---

## 🗂️ Project Structure

```
QUANT Finance/
├── app.py                      # Streamlit dashboard
├── code.ipynb                  # Full analysis notebook (cleaning → analytics → forecasting)
├── dataset.zip                 # Raw WITS/UN Comtrade HS6 extracts (2019–2025)
├── requirements.txt
├── README.md
└── outputs/
    ├── india_crude_imports_clean_2019_2025.csv
    ├── annual_summary_2019_2025.csv
    ├── annual_macro_merged_2019_2025.csv
    ├── price_volume_decomposition.csv
    ├── scenario_projections_2026_2027.csv      # Brent-assumption scenarios
    ├── predictions_2026_2027.csv                # Statistical forecast (P10/P50/P90)
    ├── supplier_predictions_2026_2027.csv       # Projected supplier shares & HHI
    ├── analytical_queries.sql
    ├── findings.md
    ├── India_Crude_Research_Report_2019_2025.docx / .md
    ├── India_Crude_Intelligence_Presentation.pptx
    ├── india_crude_interactive_dashboard.html
    ├── prediction_dashboard_2026_2027.html
    └── charts/                                  # Static figures (PNG)
```

---

## 🚀 Getting Started

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd "QUANT Finance"

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the dashboard (run from the project root)
streamlit run app.py
```

To rebuild the outputs from raw data, open `code.ipynb` and run all cells. The notebook reads `dataset.zip` and writes everything to `outputs/`.

### Dashboard modules

1. **Trade Overview & Expenditure.** Import bill and volume, with headline KPIs.
2. **Price Benchmarks & FX Impact.** India's unit value against Brent and Dubai, and the USD vs INR bill.
3. **Supplier Dynamics & HHI.** Market-share realignment, top-5 share and concentration.
4. **Decomposition & Scenarios.** Price vs volume effects and the 2026–2027 Brent-scenario projections.

---

## 📐 Methodology & Caveats

- **Source:** WITS / UN Comtrade, HS 2709, plus FRED Brent, Dubai and WTI benchmarks and USD/INR rates.
- **Unit values** use CIF customs valuations (USD per metric tonne). They are **not** bilateral FOB contract prices and are not adjusted for crude grade (API gravity or sulfur).
- **Barrel conversion** uses an indicative **7.33 bbl/MT**, a medium-sour factor, not a grade-specific figure.
- **Statistical forecast** is backtested on a short 6-year series (2019–2025), so its uncertainty bands are wide, especially for 2027 — treat the P50 as indicative, not a hard prediction.
- **Scenario projections** are illustrative, assumption-driven, and not forecasts.

---

## 🛠️ Tech Stack

`Python` · `Pandas` · `NumPy` · `DuckDB` · `Plotly` · `Matplotlib` · `SciPy` · `Statsmodels` · `scikit-learn` · `Streamlit` · `python-docx` · `python-pptx` · `OpenPyXL`

---

## 👤 Author

**Yash Wankhade**
B.Tech in Artificial Intelligence, G.H. Raisoni University, Nagpur



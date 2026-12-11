# India's Crude Oil Import Intelligence (2019–2025): Supplier Dynamics, Import Costs, Price Behaviour and Geopolitical Risk

## Executive Summary
Between 2019 and 2025, India imported **$867.23 billion** of crude petroleum oils (HS Code 2709) totaling **1,614.15 million metric tonnes (MMT)**. Annual USD import expenditure expanded from **$101.95B** in 2019 to **$138.86B** in 2025 (**5.28% CAGR**), outpacing physical volume growth from **220.12 MMT** to **262.98 MMT** (**3.01% CAGR**). In domestic currency terms, persistent rupee depreciation (USD/INR moving from **70.38** to **87.15**) amplified the annual import bill by **+68.66%**, rising from **₹71.75 lakh crore** in 2019 to **₹121.01 lakh crore** in 2025.

Over the same period, India's crude sourcing underwent a structural geopolitical realignment:
* **Russian Market-Share Surge:** Russia rose from **1.43%** ($1.46B, 2.95 MMT) in 2019 to a peak of **37.26%** ($52.73B, 92.01 MMT) in 2024 and **32.68%** ($45.38B, 88.72 MMT) in 2025 (**+31.25 percentage points** net gain).
* **Concentration Shift:** India's Top-5 supplier concentration (CR5) increased from **65.67%** in 2019 to **81.98%** in 2025, moving the Herfindahl–Hirschman Index (HHI) from an unconcentrated **1,150.63** into moderately concentrated territory (**2,098.93** in 2024; **1,793.45** in 2025).

---

## 1. Data Architecture & Methodology
* **Primary Trade Dataset:** World Integrated Trade Solution (WITS) / UN Comtrade annual partner-level import records for HS Code 2709 (2019–2025), reconciled at **0.00% variance** against reported `World` totals across all seven years.
* **Macro & Benchmark Series:** Monthly Brent, Dubai, and WTI crude prices alongside spot USD/INR rates from Federal Reserve Economic Data (FRED), aggregated to annual averages.
* **Unit Value & Barrel Convention:** Country-level unit values are computed as quantity-weighted CIF customs ratios (`USD / Metric Tonne`) and converted to indicative barrel equivalents using an industry-standard medium-sour factor of `7.33 bbl/MT`.

---

## 2. Import Expenditure, Volume & Price-vs-Volume Decomposition (Q1, Q2, Q8)
India's annual crude import performance reflects sharp regime shifts across the pre-pandemic baseline (2019), COVID-19 shock (2020–2021), and post-2022 geopolitical realignment (2022–2025):

| year | import_value_usd_bn | import_value_inr_lakh_cr | quantity_mmt | est_weighted_usd_per_bbl | brent_usd_bbl | usd_inr | top_supplier | top5_share_pct | hhi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2019 | 101.95 | 71.75 | 220.12 | 63.19 | 64.36 | 70.38 | Iraq | 65.67 | 1,150.63 |
| 2020 | 64.58 | 47.88 | 196.91 | 44.74 | 41.76 | 74.14 | Iraq | 68.29 | 1,224.58 |
| 2021 | 106.41 | 78.67 | 213.83 | 67.89 | 70.68 | 73.94 | Iraq | 68.82 | 1,193.24 |
| 2022 | 173.52 | 136.35 | 243.31 | 97.29 | 100.78 | 78.58 | Iraq | 72.65 | 1,255.84 |
| 2023 | 140.39 | 115.92 | 235.26 | 81.41 | 82.47 | 82.57 | Russia | 81.80 | 1,972.99 |
| 2024 | 141.53 | 118.40 | 241.75 | 79.87 | 80.53 | 83.66 | Russia | 83.40 | 2,098.93 |
| 2025 | 138.86 | 121.01 | 262.98 | 72.04 | 69.10 | 87.15 | Russia | 81.98 | 1,793.45 |

### Price vs. Volume Variance Decomposition
Decomposing year-over-year expenditure swings into pure volume effects, pure unit-price effects, and interaction terms shows that price volatility—rather than physical demand—drove every major bill swing between 2020 and 2023:
* **2020 COVID-19 Shock (-$37.37B YoY):** Unit-price collapse accounted for **-$29.76B** of the decline as weighted import prices fell to **$44.74/bbl**, whereas physical volume fell by a comparatively modest **-10.54%** (-$10.75B effect).
* **2022 Price Spike (+$67.11B YoY):** Rising global prices contributed **+$46.09B** as India's weighted import unit value peaked at **$97.29/bbl**, reinforced by **+13.79%** volume growth (+$14.67B).
* **2025 Volume Expansion with Price Cushioning (-$2.67B YoY):** Physical imports reached a seven-year high of **262.98 MMT** (+8.78% YoY, +$12.43B volume effect), but softer crude prices ($72.04/bbl vs. $79.87/bbl in 2024) generated a **-$13.88B** price saving.

| year | total_change_bn | volume_effect_bn | price_effect_bn | interaction_bn |
| --- | --- | --- | --- | --- |
| 2019 | N/A | N/A | N/A | N/A |
| 2020 | -37.37 | -10.75 | -29.76 | 3.14 |
| 2021 | 41.83 | 5.55 | 33.41 | 2.87 |
| 2022 | 67.11 | 14.67 | 46.09 | 6.35 |
| 2023 | -33.13 | -5.74 | -28.33 | 0.94 |
| 2024 | 1.15 | 3.87 | -2.66 | -0.07 |
| 2025 | -2.67 | 12.43 | -13.88 | -1.22 |

---

## 3. Supplier Realignment & Market Concentration (Q3–Q6, Q9)
Prior to 2022, India relied primarily on Middle Eastern and West African producers, led by Iraq (21.14% in 2019), Saudi Arabia (20.14%), UAE (9.56%), and Nigeria (9.28%). Following the 2022 Russia–Ukraine conflict and Western sanctions on Russian seaborne crude, Indian refiners rapidly scaled Russian imports, displacing traditional suppliers—most notably **Nigeria (-6.22 pp)**, **Saudi Arabia (-5.59 pp)**, **Venezuela (-5.09 pp)**, **Mexico (-3.21 pp)**, and **Iraq (-2.89 pp)**.

### Top 10 Supplier Market Share Shifts (2019 vs. 2025)
| partner | total_7yr_usd_bn | share_2019_pct | share_2022_pct | share_2025_pct | shift_2019_to_2025_pp |
| --- | --- | --- | --- | --- | --- |
| Russia | 176.98 | 1.43 | 14.72 | 32.68 | 31.25 |
| UAE | 84.18 | 9.56 | 10.28 | 10.78 | 1.22 |
| USA | 49.12 | 4.54 | 7.47 | 5.72 | 1.18 |
| Canada | 5.08 | 0.35 | 0.06 | 1.43 | 1.08 |
| Colombia | 9.27 | 0.06 | 1.12 | 1.11 | 1.06 |
| Brazil | 10.91 | 0.97 | 1.41 | 1.30 | 0.33 |
| Qatar | 9.20 | 1.15 | 1.21 | 1.09 | -0.05 |
| Angola | 17.91 | 2.74 | 1.81 | 2.21 | -0.53 |
| Oman | 9.82 | 0.90 | 2.10 | 0.33 | -0.57 |
| Egypt | 6.07 | 1.07 | 0.77 | 0.42 | -0.65 |

---

## 4. Indicative Unit Values, Benchmarks & Currency Amplification (Q7, Q10, Q11)
### Country-Wise Indicative Unit Values (2022–2025 Major Suppliers)
Across 2022–2025, Russia supplied **306.67 MMT** at a quantity-weighted indicative CIF unit value of **$561.79/MT (~$76.64/bbl)**—roughly **$11.40 to $15.04/bbl below** comparable shipments from the **USA ($88.03/bbl)**, **UAE ($88.66/bbl)**, **Saudi Arabia ($88.71/bbl)**, and **Nigeria ($91.68/bbl)**. Heavy-crude exporters **Colombia ($72.03/bbl)** and **Mexico ($76.24/bbl)** recorded slightly lower unadjusted unit values due to heavier API gravity/quality discounts.

| partner | val_2022_2025_bn | vol_2022_2025_mmt | weighted_usd_mt | est_usd_bbl |
| --- | --- | --- | --- | --- |
| Colombia | 6.92 | 13.11 | 528.00 | 72.03 |
| Mexico | 7.73 | 13.83 | 558.86 | 76.24 |
| Russia | 172.29 | 306.67 | 561.79 | 76.64 |
| Brazil | 6.73 | 11.63 | 578.47 | 78.92 |
| Iraq | 118.81 | 203.65 | 583.41 | 79.59 |
| Qatar | 5.88 | 9.43 | 623.43 | 85.05 |
| Angola | 12.12 | 19.35 | 626.24 | 85.44 |
| Kuwait | 21.39 | 33.85 | 631.90 | 86.21 |
| USA | 30.43 | 47.16 | 645.25 | 88.03 |
| UAE | 54.90 | 84.48 | 649.84 | 88.66 |
| Saudi Arabia | 96.11 | 147.80 | 650.27 | 88.71 |
| Nigeria | 18.56 | 27.62 | 672.04 | 91.68 |
| Oman | 5.13 | 7.32 | 701.18 | 95.66 |

### Statistical Hypothesis Tests & Econometric Elasticities
1. **Regime Price Shift (COVID vs. Post-War):** Supplier unit values differed substantially between 2020–2021 (mean **$57.43/bbl**) and 2022–2025 (mean **$90.65/bbl**), yielding Welch's **$t = -4.785$ ($p < 0.0001$)**.
2. **Russia vs. Non-Russian Major Suppliers (2022–2025):** Russia's unweighted annual mean (**$79.17/bbl**) averaged **$12.35/bbl** below non-Russian major suppliers (**$91.52/bbl**), with Welch's **$t = -1.408$ ($p = 0.1749$)** and Mann–Whitney **$p = 0.3878$**. The higher $p$-value reflects small sample size ($n = 4$ annual observations) and the 2022 transition year ($94.10/bbl), whereas 2023–2025 ($74.63, $78.18, and $69.78/bbl) captured sustained discounts.
3. **Benchmark Tracking & Rupee Depreciation:** India's weighted import unit value correlated at **$r = 0.99$** with both Brent and Dubai benchmarks. Because USD/INR depreciated from **70.38** (2019) to **87.15** (2025), currency movements amplified domestic costs—in 2025, India's USD import bill fell **-1.89%**, yet its INR import bill still rose **+2.20%** (from ₹118.40 lakh crore to ₹121.01 lakh crore). A log-log OLS specification ($R^2 = 0.999$, $N = 7$) estimates positive elasticities of **0.83** ($p < 0.001$) with respect to Brent, **1.24** ($p = 0.005$) with respect to USD/INR, and **1.12** ($p = 0.007$) with respect to import volume.

---

## 5. 2026–2027 Crude Import Expenditure Scenarios (Q12)
Using 2025 import volume (**262.98 MMT**) and India's recent 3-year average spread against Brent (**+$0.41/bbl** at `7.33 bbl/MT`), the table below models India's projected crude import bill across three macro regimes:

| Scenario | Year | Assumed_Brent_USD_bbl | Est_India_Import_USD_bbl | Projected_Volume_MMT | Projected_Bill_USD_Bn | Projected_Bill_INR_Lakh_Cr |
| --- | --- | --- | --- | --- | --- | --- |
| Low Price / Soft Demand | 2026 | 65.00 | 65.41 | 268.24 | 128.60 | 113.19 |
| Low Price / Soft Demand | 2027 | 65.00 | 65.41 | 273.60 | 131.17 | 117.76 |
| Baseline Trend | 2026 | 80.00 | 80.41 | 270.89 | 159.66 | 143.31 |
| Baseline Trend | 2027 | 80.00 | 80.41 | 279.04 | 164.46 | 150.58 |
| High Geopolitical Shock | 2026 | 100.00 | 100.41 | 272.18 | 200.32 | 185.05 |
| High Geopolitical Shock | 2027 | 100.00 | 100.41 | 281.71 | 207.33 | 195.35 |

---

## 6. Strategic Takeaways & Limitations
* **Strategic Balance Between Cost & Concentration:** Discounted Russian crude materially cushioned India's import bill during 2023–2025, but pushing Top-5 supplier concentration above **81%** and HHI above **1,790** increases exposure to bilateral shipping, insurance, and sanctions friction. Maintaining flexible term and spot optionality across Middle Eastern, Atlantic Basin, and Americas suppliers remains critical.
* **Methodological Limitations:** (1) WITS unit values reflect CIF customs declarations unadjusted for crude API gravity, sulfur content, or freight distance; (2) barrel conversions apply a uniform `7.33 bbl/MT` factor across all grades; and (3) annual macro regressions ($N = 7$) reflect structural co-movement rather than high-frequency monthly dynamics.

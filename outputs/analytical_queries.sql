-- ============================================================================
-- India Crude Oil Import Intelligence (2019–2025) — Analytical SQL Queries
-- Commodity: HS Code 2709 (Crude Petroleum Oils) | Source: WITS / UN Comtrade
-- ============================================================================

-- Q1 & Q2: Annual Import Expenditure, Volume, Weighted Unit Value & YoY Growth
WITH annual AS (
    SELECT
        year,
        ROUND(SUM(import_value_usd) / 1e9, 2) AS import_value_usd_bn,
        ROUND(SUM(quantity_mmt), 2)           AS quantity_mmt,
        ROUND(SUM(import_value_usd) / NULLIF(SUM(quantity_mt), 0), 2) AS weighted_usd_mt,
        COUNT(DISTINCT partner)               AS active_suppliers
    FROM crude_imports_partner
    GROUP BY year
)
SELECT
    year,
    import_value_usd_bn,
    ROUND((import_value_usd_bn - LAG(import_value_usd_bn) OVER (ORDER BY year))
          / NULLIF(LAG(import_value_usd_bn) OVER (ORDER BY year), 0) * 100, 2) AS yoy_value_pct,
    quantity_mmt,
    weighted_usd_mt,
    ROUND(weighted_usd_mt / 7.33, 2) AS est_usd_bbl,
    active_suppliers
FROM annual
ORDER BY year;

-- Q4: Russia's Crude Oil Supply Trajectory (2019–2025)
SELECT
    year,
    ROUND(import_value_usd / 1e9, 2) AS russia_value_usd_bn,
    ROUND(quantity_mmt, 2)           AS russia_volume_mmt,
    ROUND(market_share_pct, 2)       AS russia_share_pct,
    ROUND(unit_value_usd_mt, 2)      AS russia_usd_mt,
    ROUND(est_unit_value_usd_bbl, 2) AS russia_est_usd_bbl
FROM crude_imports_partner
WHERE partner = 'Russia'
ORDER BY year;

-- Q5: Major Supplier Market Share Shifts (2019 vs. 2025)
SELECT
    partner,
    ROUND(SUM(import_value_usd) / 1e9, 2) AS total_7yr_usd_bn,
    ROUND(MAX(CASE WHEN year = 2019 THEN market_share_pct ELSE 0 END), 2) AS share_2019_pct,
    ROUND(MAX(CASE WHEN year = 2022 THEN market_share_pct ELSE 0 END), 2) AS share_2022_pct,
    ROUND(MAX(CASE WHEN year = 2025 THEN market_share_pct ELSE 0 END), 2) AS share_2025_pct,
    ROUND(
        MAX(CASE WHEN year = 2025 THEN market_share_pct ELSE 0 END)
      - MAX(CASE WHEN year = 2019 THEN market_share_pct ELSE 0 END), 2
    ) AS shift_2019_to_2025_pp
FROM crude_imports_partner
GROUP BY partner
HAVING SUM(import_value_usd) > 5e9
ORDER BY shift_2019_to_2025_pp DESC;

-- Q6: Annual Supplier Concentration — Top-5 Dependency (CR5) & HHI
WITH ranked AS (
    SELECT
        year,
        partner,
        market_share_pct,
        ROW_NUMBER() OVER (PARTITION BY year ORDER BY import_value_usd DESC) AS rnk
    FROM crude_imports_partner
)
SELECT
    year,
    ROUND(SUM(CASE WHEN rnk <= 5 THEN market_share_pct ELSE 0 END), 2) AS top5_share_pct,
    ROUND(SUM(market_share_pct * market_share_pct), 2) AS hhi_index
FROM ranked
GROUP BY year
ORDER BY year;

-- Q7: Post-War Quantity-Weighted Unit Values by Major Supplier (2022–2025)
SELECT
    partner,
    ROUND(SUM(import_value_usd) / 1e9, 2)                                  AS val_2022_2025_bn,
    ROUND(SUM(quantity_mmt), 2)                                            AS vol_2022_2025_mmt,
    ROUND(SUM(import_value_usd) / NULLIF(SUM(quantity_mt), 0), 2)          AS weighted_usd_mt,
    ROUND((SUM(import_value_usd) / NULLIF(SUM(quantity_mt), 0)) / 7.33, 2) AS est_usd_bbl
FROM crude_imports_partner
WHERE year BETWEEN 2022 AND 2025
  AND quantity_mt IS NOT NULL
GROUP BY partner
HAVING SUM(import_value_usd) > 5e9
ORDER BY weighted_usd_mt ASC;

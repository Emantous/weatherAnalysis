# Summer Temperature Analysis (1980–2025) — 3 Most Populous Cities

## 🎯 Project Goal

Leverage a daily June–August dataset (afternoon & night temperatures) for the 3 most populated cities (1980–2025) to build a rigorous, production‑quality data analysis and a Tableau story that surfaces climate and comfort insights, trends, and extremes.

---

## 🧭 Research Questions & KPIs

**City-level & cross-city**

* Long-term trend in afternoon temperatures (JJA) per city
* Long-term trend in night temperatures (JJA) per city
* Diurnal Temperature Range (DTR = Afternoon − Night): trend & variability
* Hot days (≥ 30°C), very hot days (≥ 35°C) — counts & share by summer
* Tropical nights (night ≥ 20°C) — counts & share by summer
* Heatwaves: ≥ 3 consecutive hot days (≥ 30°C) with at least one tropical night; duration & intensity
* Record highs/lows per city, per decade; first/last occurrence
* Anomalies vs. baseline (1981–2010 climatology): city & summer
* Return period estimates for extreme afternoon temps (empirical quantiles)
* Convergence/divergence between cities (are their trends similar?)

**Key KPIs** (per city & aggregated):

* 📈 Trend slope (Sen’s slope) + significance (Mann–Kendall p-value)
* 🌡️ Mean JJA Afternoon, Mean JJA Night, Mean JJA DTR by decade
* 🔥 Hot-day count / summer; 🥵 Very-hot-day count / summer
* 🌙 Tropical-night count / summer
* 🔗 Heatwave count, mean duration, max duration per summer
* 🧭 Warmest 5 summers & coolest 5 summers by afternoon mean
* ⚠️ New records in 2010–2025 window vs 1980–2009

---

## 🧹 Data Schema & Definitions

**Input columns**

* `date` (YYYY-MM-DD, J–A only)
* `city` (string; 3 values)
* `temp_afternoon` (float)
* `temp_night` (float)

**Derived columns**

* `dtr_c = temp_afternoon_c - temp_night_c`
* `summer_year`  (year of the date; June–August belong to same calendar year)
* `decade` (e.g., 1980s, 1990s, …)
* `is_hot_day = temp_afternoon_c >= 30`
* `is_very_hot_day = temp_afternoon_c >= 35`
* `is_tropical_night = temp_night_c >= 20`
* `heatwave_id` (ID grouping consecutive `is_hot_day` sequences ≥ 3 days; sequence must include ≥1 tropical night)
* `anomaly_afternoon_c = temp_afternoon_c - climatology_afternoon_1981_2010`
* `anomaly_night_c = temp_night_c - climatology_night_1981_2010`
* `anomaly_dtr_c = dtr_c - climatology_dtr_1981_2010`

**Climatology**

* Compute 1981–2010 day-of-year climatology per city (J–A only), then subtract to form anomalies.

---

## 🔧 Feature Engineering Steps

1. **Clean & validate**

   * Drop/flag duplicates; ensure no winter months; enforce \[1980–2025].
   * Sanity bounds: −10 ≤ night ≤ 40, −5 ≤ afternoon ≤ 50; flag outliers.
   * Check day coverage per summer per city (should be 92 days for JJA in non-leap years, 92/92/92). Document gaps.
2. **Climatology & anomalies**

   * For each city & day-of-year (DOY), compute mean (1981–2010) for afternoon, night, DTR.
   * Subtract to get anomalies; summarize by summer.
3. **Events & counts**

   * Hot days, very hot days, tropical nights flagged.
   * Heatwaves: run-length encode sequences; compute metrics (count, duration, mean/max intensity).
4. **Extremes**

   * Summer maxima of afternoon temps per city; empirical return levels via quantiles (e.g., 90th, 95th, 99th).
   * Optional: GEV fit with caution; report uncertainty.
5. **Trends & changepoints**

   * Mann–Kendall test + Sen’s slope for JJA means/counts.
   * Changepoint detection on night temps/DTR (e.g., PELT/Bayesian; or simple binary segmentation). Document method.

---

## 🧪 Data Quality (DQA) & Tests

* Completeness: % of days present by city/summer; fail if < 95%.
* Consistency: afternoon ≥ night for same day? (not strictly guaranteed; flag when night > afternoon by > 2°C)
* Range checks; duplicates.
* Reproducibility: lock versions (requirements.txt) & random seeds.

---

## 📊 Tableau Deliverables

**A. Story: “Summer Warming & Comfort” (4–6 points)**

1. Overview KPIs (per city) — trends since 1980
2. Heatwave evolution — counts & durations
3. Nights are warming faster? — night vs afternoon trends
4. DTR shrinking or widening? — implications for comfort
5. Record summers & extremes — new records since 2010
6. City comparison — which city is ‘hardest to sleep’ (tropical nights)

**B. Dashboards**

1. **City Overview**

   * Big numbers: Mean JJA Afternoon/Night, DTR, Hot Days, Tropical Nights, Heatwaves
   * Trend lines with Sen’s slope annotation
   * Calendar heatmap (JJA grid) colored by afternoon temp or anomaly
2. **Heatwave Explorer**

   * Gantt-like view: heatwave episodes per summer (bars by start–end)
   * Distributions of heatwave duration & intensity
3. **Night Comfort**

   * Tropical night counts over time; streaks; % of nights in a summer
   * Compare cities with small multiples
4. **Extremes & Records**

   * Top-N hottest afternoons per city; decade badges
   * Empirical return level chart (quantile vs probability)

**Calculated Fields (Tableau)**

* `Is Hot Day` → `IF [temp_afternoon_c] >= 30 THEN 1 ELSE 0 END`
* `Is Very Hot Day` → `IF [temp_afternoon_c] >= 35 THEN 1 ELSE 0 END`
* `Is Tropical Night` → `IF [temp_night_c] >= 20 THEN 1 ELSE 0 END`
* Prefer precomputing `heatwave_id` in Python; visualized as a Bar (start/end) using `MIN([date])`, `MAX([date])` per `heatwave_id`.

**Export for Tableau**

* `processed/summer_city_daily.csv` — daily with features
* `processed/summer_city_summaries.csv` — per city × summer aggregates
* `processed/heatwaves.csv` — heatwave episodes with start/end/metrics

---

## 📐 Statistical Methods (documented in notebooks)

* Trend detection: **Mann–Kendall** (non-parametric) + **Sen’s slope**
* Seasonality/trend decomposition (STL) on daily anomalies (optional)
* Changepoint detection for means (e.g., `ruptures` PELT)
* Extremes via empirical quantiles; optional GEV (with caveats)
* Uncertainty via bootstrap confidence intervals for slopes & counts

---

## 🔄 Reproducibility & CI

* `requirements.txt` with pinned versions
* GitHub Actions workflow:

  * Run tests (data quality + unit)
  * Execute notebooks (papermill) to regenerate artifacts
  * Upload `processed/*.csv` as CI artifacts
* Optional: pre-commit hooks (black, isort, flake8) and nbstripout

---

## ✅ Deliverables Checklist

* [ ] Cleaned daily dataset with QA report
* [ ] Feature-engineered daily dataset (for Tableau)
* [ ] Summer-level and heatwave-level aggregates
* [ ] Statistical trend report (with p-values and CIs)
* [ ] Tableau story + dashboards (twbx) using exported extracts
* [ ] README with methodology, assumptions, and limitations
* [ ] Automated CI pipeline + tests

---

## 🚀 Quickstart

1. Place your raw export in `data/raw/summer_temps.csv` with columns: `date, city, temp_afternoon_c, temp_night_c`.
2. Create a virtual environment and install deps:

   ```bash
   pip install -r requirements.txt
   ```
3. Run data prep + features to produce Tableau-ready CSVs:

   ```bash
   python -m src.data_prep \
     --input data/raw/summer_temps.csv \
     --out data/interim/summer_temps_clean.parquet

   python -m src.features \
     --input data/interim/summer_temps_clean.parquet \
     --out data/processed/summer_city_daily.csv

   python -m src.export \
     --daily data/processed/summer_city_daily.csv \
     --summaries data/processed/summer_city_summaries.csv \
     --heatwaves data/processed/heatwaves.csv \
     --hyper tableau/extracts/SummerTemps.hyper
   ```
4. Open `tableau/Summer_Temps.twbx` → Replace Extract → point to `SummerTemps.hyper`.

---

## 🧩 Assumptions & Limitations

* Only JJA months; shoulder-season changes are out of scope.
* No humidity/wind → Heat Index or WBGT not computed; focus on temperature-only comfort proxies (tropical nights, hot days).
* Urban heat island is discussed qualitatively via city differences but not isolated causally.

---

## 📚 References (methodology)

* Mann–Kendall & Sen’s slope (trend detection)
* Changepoint detection (ruptures/PELT)
* Extreme value analysis (overview)

---

## 📄 License

Choose a permissive license like MIT.

---

## 🧰 Requirements (example)

```
pandas
numpy
scipy
matplotlib
statsmodels
pymannkendall
ruptures
pyarrow
hyperframe  # or tableauhyperapi
papermill
pytest
```

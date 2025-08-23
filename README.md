# 🌡️ Summer Temperatures in 3 Cities (1980–2025)

## 📖 Overview
This project visualizes how **summer temperatures (June–August)** evolved in the **three most populated cities** between **1980–2025**.  
Using **Tableau dashboards**, we explore long-term warming, hot days, and tropical nights to tell a clear climate story.

---

## 🎯 Goals
- Prepare dataset (`date, city, afternoon, night`).  
- Create Tableau dashboards & a Story.  
- Show insights through **interactive visualizations**.  

---

## 📊 Dashboards

1️⃣ **Trends Over Time**  
*Average afternoon & night temps per summer*  
👉 ![Weather Schema](schemas/Trends_Over_Time.png)

2️⃣ **Hot Days & Tropical Nights**  
*Counts of ≥30 °C afternoons & ≥20 °C nights*  
👉 ![Weather Schema](schemas/Hot_Days_&_Tropical_Nights.png)

3️⃣ **Heatmap Calendar**  
*Daily temps visualized as a heatmap*  
👉 ![Weather Schema](schemas/Heatmap_Calendar.png)

4️⃣ **City Comparison**  
*Side-by-side metrics for 3 cities reveals cities with bigger day-night swings*  
👉 ![Weather Schema](schemas/City_Comparison.png)

---

## ⚙️ Data Prep
- Added columns.  
- Parsed dates & standardized city names.  
- Exported to `data/processed.csv`.  

---

## 📌 Insights

### 1. **Average DTR-C (Diurnal Temperature Range) Comparison**

- **Tokyo** has the **highest average DTR-C (~4.4°C)**, indicating a larger difference between day and night temperatures.
- **Delhi** and **Shanghai** have similar DTR-C values (~3.6–3.7°C), suggesting more consistent temperatures between day and night.

**Insight:** 
> Tokyo experiences greater temperature fluctuations daily compared to the other cities, which may affect comfort levels and energy usage (e.g., heating/cooling).

---

### 2. **Number of Hot Days + Tropical Nights Over Time**

- **Delhi** maintains consistently **high numbers** across all years (~140–165 days).
- **Shanghai** shows a **rising trend**, with values spiking in **2025 (~138 days)**.
- **Tokyo** also shows an **increase**, reaching **~129 days in 2025**, up from very low values (~10 days) in 1985.

**Insight:**
> Both Shanghai and Tokyo have experienced a **dramatic rise** in extreme heat events in recent decades, possibly due to climate change, while Delhi has consistently had high counts.

---

### 3. **Long-Term Trends in Average Afternoon and Night Temperatures**

### Afternoon Temperatures:
- **Delhi** leads with the highest average afternoon temperatures (~33–34°C).
- **Shanghai** has seen a **steady rise**, surpassing **30°C in recent years**.
- **Tokyo** shows a similar trend, now averaging just under 30°C.

### Night Temperatures:
- **Delhi** remains warmest at night (~29–30°C), with modest fluctuation.
- **Shanghai** and **Tokyo** have both seen increases:
  - **Tokyo:** From ~22°C (1980s) to **~26°C (2025)**
  - **Shanghai:** From ~24.5°C to **~27.5°C**

**Insight:**
> All three cities are experiencing **warming trends**, especially at night, reducing nighttime cooling and increasing heat stress.

---

### 4. **Average Temperature Heatmap (Afternoon Temperatures)**

- The hottest average afternoons are concentrated in **August**, followed by **July**.
- **June** has more variability with some cooler days.
- The **heat consistently intensifies** through the summer months, peaking in late July and August.

**Insight:**
> Urban populations in these cities face **peak thermal stress in August**, aligning with public health and infrastructure planning needs.

---

## Summary of Key Takeaways:

- **Tokyo** has the **highest diurnal variation** in temperature.
- **Delhi** maintains **high heat stress levels year-round**, while **Shanghai** and **Tokyo** are **catching up**.
- All cities show **warming trends** both during the day and night, with **notable acceleration post-2000**.
- **Extreme heat days** are increasing, especially in **Shanghai** and **Tokyo**, suggesting growing urgency for **climate adaptation strategies**.

---

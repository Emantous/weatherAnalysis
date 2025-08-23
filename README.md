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

### 1️⃣ Increasing Hot Days
- The **number of days with afternoon temperatures ≥ 30 °C** has steadily increased since the 1980s.  
- Some cities now experience **twice as many hot days per summer** compared to 1980–1990.

### 2️⃣ Warming Nights
- **Night temperatures have risen faster than afternoon temperatures**, reducing nighttime relief.  
- Leads to **more tropical nights (≥ 20 °C)**, affecting sleep, health, and energy use.

### 3️⃣ More Frequent Heatwaves
- **Consecutive hot days** are getting longer, showing **increased heatwave frequency**.  
- Larger cities show stronger **urban heat island effects**.

### 4️⃣ Seasonal Shifts
- **June is warming faster** in some cities, indicating the **summer season is starting earlier**.  
- Impacts agriculture, tourism, and energy demand.

### 5️⃣ Temperature Extremes
- Occurrences of **afternoons ≥ 35 °C** are becoming more common.  
- Nights staying above 25 °C are more frequent, **reducing recovery periods** for humans and ecosystems.

### 6️⃣ Day-Night Temperature Range
- **Smaller daily temperature ranges** over decades indicate **warmer nights**, even if afternoons stay roughly the same.  
- Cities with the largest decreases in range are likely **most affected by climate change**.

### 7️⃣ City Comparisons
- Some cities heat up faster than others in both day and night temperatures.  
- Differences highlight **local climate trends** and **urbanization effects**.

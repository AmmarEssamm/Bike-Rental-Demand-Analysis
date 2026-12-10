# Bike Rental Demand Analysis

Hourly bike-rental demand over two full years (2011–2012): 17,544 hours, 3,334,225 rentals. The analysis asks what moves demand — weather, season, hour, and rider type — and what that means for fleet operations.

## Key findings (computed from `Bikes.csv`)

- **Season dominates:** summer averages 257.8 rentals/hour vs winter's 96.2 — a 2.7× swing
- **Weather is brutal:** clear skies 213.8/hr, rain 76.3, snow just 6.2; temperature correlates 0.52 with demand
- **Commuter peaks:** demand crests at 17:00; registered riders are 81.6% of all rentals
- Total recorded profit across the period: 22,262,787 (dataset units)

## Data & tools

- **Data:** `Bikes.csv` — hourly rentals with season, weather, temperature, humidity, wind, casual vs registered split, and profit
- **Tools:** Python, pandas, NumPy, matplotlib, seaborn, plotly

## How to run

```bash
pip install -r requirements.txt
jupyter notebook Bike_Rental_EDA.ipynb
streamlit run dashboard.py
```

## Demand forecasting (Bike_Rental_Forecasting.ipynb)

Gradient boosting on weather + calendar features, evaluated on a time-based split (train on the past, test on the future):

| Model | Test MAE (rentals/hour) |
|---|---|
| Naive (training mean) | 178.6 |
| Ridge regression | 114.6 |
| HistGradientBoosting | 53.4 |
| HistGB + lag features (24h/168h) | **49.3** |

Mean demand is 190/hour, so the final model is off by about a quarter of typical demand. Error peaks at 17:00 (125.8) — the evening commute is where weather swings bite hardest. At this accuracy the forecast supports pre-positioning bikes before peaks and holding back rebalancing on bad-weather days.

## Interactive dashboard (dashboard.py)

A Streamlit app over the same data: sidebar filters for season, weather, and date range; KPI cards for total revenue, casual vs registered riders, and total rentals; Plotly charts for revenue by year and quarter and demand patterns. Data loading is cached so filters stay responsive.

```bash
streamlit run dashboard.py
```

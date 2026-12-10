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
```

## Next step: demand forecasting

The EDA points straight at a forecasting problem: predict next-hour demand from weather + calendar features so bikes can be rebalanced before peaks. A gradient-boosting baseline on these features cuts hourly MAE from 178.6 (naive mean) to about 53 rentals/hour — the modeling notebook is in progress.

"""
Bikes Rental Dashboard (Streamlit)

Interactive dashboard over hourly bike-rental data: sidebar filters
(season, weather, date range), four KPI cards (revenue, casual riders,
registered riders, total rentals), and four revenue views
(by year, by quarter, by month, daily trend).

Run with:  streamlit run dashboard.py
Data file: Bikes_Data.csv (same folder)
"""

import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Page configuration
st.set_page_config(
    page_title="Bikes Rental Dashboard",
    page_icon="🚲",
    layout="wide",
)


# 2. Load and prepare the data (cached so filters stay fast)
@st.cache_data
def load_rentals() -> pd.DataFrame:
    rentals = pd.read_csv("Bikes_Data.csv")
    rentals["datetime"] = pd.to_datetime(rentals["datetime"])
    rentals["date"] = rentals["datetime"].dt.date
    return rentals


rentals = load_rentals()

# 3. Sidebar filters (empty selection means "all")
st.sidebar.header("Filter panel")

selected_seasons = st.sidebar.multiselect(
    "Select Season", options=rentals["season"].unique()
)
selected_seasons = rentals["season"].unique() if selected_seasons == [] else selected_seasons

selected_weather = st.sidebar.multiselect(
    "Select Weather", options=rentals["weather"].unique()
)
selected_weather = rentals["weather"].unique() if selected_weather == [] else selected_weather

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(rentals["date"].min(), rentals["date"].max()),
    min_value=rentals["date"].min(),
    max_value=rentals["date"].max(),
)
start_date = date_range[0]
end_date = date_range[1] if len(date_range) == 2 else date_range[0]

filtered_rentals = rentals[
    (rentals["season"].isin(selected_seasons))
    & (rentals["weather"].isin(selected_weather))
    & (rentals["date"] >= start_date)
    & (rentals["date"] <= end_date)
]


# 4. KPI cards, formatted in K / M
def format_number(value: float, is_currency: bool = False) -> str:
    prefix = "$" if is_currency else ""
    if abs(value) >= 1_000_000:
        return f"{prefix}{value / 1_000_000:.2f}M"
    if abs(value) >= 1_000:
        return f"{prefix}{value / 1_000:.2f}K"
    return f"{prefix}{value:,.2f}" if is_currency else f"{value:,}"


total_revenue = filtered_rentals["Profit"].sum()
total_casuals = filtered_rentals["casual"].sum()
total_registered = filtered_rentals["registered"].sum()
total_rented_bikes = filtered_rentals["rented_bikes_count"].sum()

revenue_card, casuals_card, registered_card, rentals_card = st.columns(4)
revenue_card.metric(label="Total Revenue", value=format_number(total_revenue, is_currency=True))
casuals_card.metric(label="Total Casuals", value=format_number(total_casuals))
registered_card.metric(label="Total Registered", value=format_number(total_registered))
rentals_card.metric(label="Total Rented Bikes", value=format_number(total_rented_bikes))

st.markdown("---")

# 5. Visuals (2x2 grid on one page)
left_column, right_column = st.columns(2)

# Visual 1: Revenue by year
with left_column:
    revenue_by_year = (
        filtered_rentals.groupby("year", as_index=False)["Profit"]
        .sum()
        .sort_values("year")
    )
    revenue_by_year["year"] = revenue_by_year["year"].astype(str)
    year_chart = px.bar(
        revenue_by_year,
        x="year",
        y="Profit",
        title="Revenue by Year",
        labels={"year": "Year", "Profit": "Revenue ($)"},
        text_auto=".2s",
        color="year",
    )
    year_chart.update_xaxes(type="category")
    year_chart.update_layout(showlegend=False)
    st.plotly_chart(year_chart, use_container_width=True)

# Visual 2: Quarterly revenue
with right_column:
    revenue_by_quarter = (
        filtered_rentals.groupby("quarter", as_index=False)["Profit"]
        .sum()
        .sort_values("quarter")
    )
    quarter_chart = px.bar(
        revenue_by_quarter,
        x="quarter",
        y="Profit",
        title="Quarterly Revenue",
        labels={"quarter": "Quarter", "Profit": "Revenue ($)"},
        text_auto=".2s",
        color="quarter",
    )
    quarter_chart.update_layout(showlegend=False)
    st.plotly_chart(quarter_chart, use_container_width=True)

left_column, right_column = st.columns(2)

# Visual 3: Revenue by month
with left_column:
    revenue_by_month = (
        filtered_rentals.groupby(["month", "month_name"], as_index=False)["Profit"]
        .sum()
        .sort_values("month")
    )
    month_chart = px.line(
        revenue_by_month,
        x="month_name",
        y="Profit",
        title="Revenue by Month",
        labels={"month_name": "Month", "Profit": "Revenue ($)"},
        markers=True,
    )
    st.plotly_chart(month_chart, use_container_width=True)

# Visual 4: Daily revenue trend
with right_column:
    revenue_by_day = (
        filtered_rentals.groupby("date", as_index=False)["Profit"]
        .sum()
        .sort_values("date")
    )
    daily_chart = px.area(
        revenue_by_day,
        x="date",
        y="Profit",
        title="Daily Revenue Trend",
        labels={"date": "Date", "Profit": "Revenue ($)"},
    )
    st.plotly_chart(daily_chart, use_container_width=True)

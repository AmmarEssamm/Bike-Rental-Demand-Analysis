
import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Configuration
st.set_page_config(
    page_title="Bikes Rental Dashboard",
    page_icon="🚲",
    layout="wide"
)

# 2. Load & Prepare Data (cached so filters stay fast)
@st.cache_data
def load_rentals():
    return pd.read_csv('Bikes_Data.csv')

rentals = load_rentals()

rentals['datetime'] = pd.to_datetime(rentals['datetime'])
rentals['date'] = rentals['datetime'].dt.date

#3. filter data
st.sidebar.header('Filter panel')


season = st.sidebar.multiselect('Select Season', options=rentals['season'].unique())
season = rentals['season'].unique() if season == [] else season

weather = st.sidebar.multiselect('Select Weather', options=rentals['weather'].unique())
weather = rentals['weather'].unique() if weather == [] else weather


date_range = st.sidebar.date_input(
    'Select Date Range',
    value=(rentals['date'].min(), rentals['date'].max()),
    min_value=rentals['date'].min(),
    max_value=rentals['date'].max()
)


start_date = date_range[0]
end_date = date_range[1] if len(date_range) == 2 else date_range[0]

rentals = rentals[
    (rentals['season'].isin(season)) &
    (rentals['weather'].isin(weather)) &
    (rentals['date'] >= start_date) &
    (rentals['date'] <= end_date)
]

total_revenue = rentals['Profit'].sum()
total_casuals = rentals['casual'].sum()
total_registered = rentals['registered'].sum()
total_rented_bikes = rentals['rented_bikes_count'].sum()


kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric(label="Total Revenue", value=f"${total_revenue:,.2f}")
kpi2.metric(label="Total Casuals", value=f"{total_casuals:,}")
kpi3.metric(label="Total Registered", value=f"{total_registered:,}")
kpi4.metric(label="Total Rented Bikes", value=f"{total_rented_bikes:,}")


st.markdown("---")

# 6. Visuals (2x2 Grid on 1 Page)
col1, col2 = st.columns(2)

# Visual 1: Revenue by Year
with col1:
    revenue_by_year = (
        rentals.groupby("year", as_index=False)["Profit"]
        .sum()
        .sort_values("year")
    )
    revenue_by_year["year"] = revenue_by_year["year"].astype(str)
    revenue_year_chart = px.bar(
        revenue_by_year,
        x="year",
        y="Profit",
        title="Revenue by Year",
        labels={"year": "Year", "Profit": "Revenue ($)"},
        text_auto=".2s",
        color="year"
    )
    revenue_year_chart.update_layout(showlegend=False)
    st.plotly_chart(revenue_year_chart, use_container_width=True)

# Visual 2: Quarterly Revenue
with col2:
    revenue_by_quarter = (
        rentals.groupby("quarter", as_index=False)["Profit"]
        .sum()
        .sort_values("quarter")
    )
    revenue_quarter_chart = px.bar(
        revenue_by_quarter,
        x="quarter",
        y="Profit",
        title="Quarterly Revenue",
        labels={"quarter": "Quarter", "Profit": "Revenue ($)"},
        text_auto=".2s",
        color="quarter"
    )
    revenue_quarter_chart.update_layout(showlegend=False)
    st.plotly_chart(revenue_quarter_chart, use_container_width=True)

col3, col4 = st.columns(2)

# Visual 3: Revenue by Month
with col3:
    rev_month = (
        rentals.groupby(["month", "month_name"], as_index=False)["Profit"]
        .sum()
        .sort_values("month")
    )
    fig_month = px.line(
        rev_month,
        x="month_name",
        y="Profit",
        title="Revenue by Month",
        labels={"month_name": "Month", "Profit": "Revenue ($)"},
        markers=True
    )
    st.plotly_chart(fig_month, use_container_width=True)

# Visual 4: Daily Revenue
with col4:
    rev_daily = (
        rentals.groupby("date", as_index=False)["Profit"]
        .sum()
        .sort_values("date")
    )
    fig_daily = px.area(
        rev_daily,
        x="date",
        y="Profit",
        title="Daily Revenue Trend",
        labels={"date": "Date", "Profit": "Revenue ($)"}
    )
    st.plotly_chart(fig_daily, use_container_width=True)

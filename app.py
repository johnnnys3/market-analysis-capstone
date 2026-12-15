## Ghana food price forecast app
## Run from the project folder:  streamlit run app.py
## Shows the forecast that notebooks/prediction.ipynb saved, so the app always matches the notebook.
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Ghana Food Price Forecast", page_icon="🌽", layout="wide")


@st.cache_data
def load_data():
    ## past prices: one row per market and month
    history = pd.read_csv("data/processed/cleaned_food_prices.csv", parse_dates=["date"])
    ## forecast made by the prediction notebook: one row per market, food and month
    forecast = pd.read_csv("data/processed/forecast_dec2026_2027.csv", parse_dates=["target_date"])
    return history, forecast


history, forecast = load_data()

## the amount each price is for, from the "components" column of the raw data; prices are in Ghana cedis (GHS)
UNITS = {"cassava": "91 kg", "cowpeas": "109 kg", "groundnuts": "82 kg", "maize": "100 kg", "millet": "93 kg",
         "oil": "18 litres", "oranges": "20 kg", "sorghum": "109 kg", "tomatoes": "52 kg", "yam": "100 tubers"}

st.title("🌽 Ghana Food Price Forecast")
st.caption("Monthly prices for 44 markets, with the forecast from December 2026 to December 2027.")

## pick a market and a food
col1, col2 = st.columns(2)
market = col1.selectbox("Market", sorted(forecast["market"].unique()))
food = col2.selectbox("Food", sorted(forecast["food"].unique()), format_func=lambda f: f"{f.title()} (per {UNITS[f]})")
unit = f"GHS per {UNITS[food]}"

## past prices for this market and food, last 10 years only
past = history.loc[history["market"] == market, ["date", food + "_close"]]
past = past.rename(columns={food + "_close": "Past price"}).set_index("date")
past = past[past.index >= past.index.max() - pd.DateOffset(years=10)]

## forecast for this market and food
future = forecast[(forecast["market"] == market) & (forecast["food"] == food)]
future = future.rename(columns={"target_date": "date", "predicted_price": "Forecast"}).set_index("date")[["Forecast"]]

## headline numbers: latest real price vs the forecast for the last month
last_month = past.index.max()
last_price = past["Past price"].iloc[-1]
end_month = future.index.max()
end_price = future["Forecast"].iloc[-1]
change = (end_price / last_price - 1) * 100

m1, m2 = st.columns(2)
m1.metric(f"Latest price ({last_month:%b %Y})", f"GHS {last_price:,.2f}")
m2.metric(f"Forecast ({end_month:%b %Y})", f"GHS {end_price:,.2f}", f"{change:+.1f}%")

## one chart: past prices, then the forecast; the forecast line starts at the latest real price so the two join up
joined = pd.concat([past, future], axis=1)
joined.loc[last_month, "Forecast"] = last_price
st.subheader(f"{food.title()} in {market} ({unit})")
st.line_chart(joined, y=["Past price", "Forecast"], y_label=f"Price ({unit})", x_label="Month",
              color=["#1f77b4", "#ff7f0e"])  ## blue = past, orange = forecast

## forecast table, month by month
with st.expander("Forecast month by month"):
    table = future.rename(columns={"Forecast": f"Forecast ({unit})"})
    table.index = table.index.strftime("%b %Y")
    st.dataframe(table.round(2), width="stretch")

st.caption(f"Model: {forecast['model used'].iloc[0]}. Forecast made with notebooks/prediction.ipynb. Re-run that notebook to update it.")

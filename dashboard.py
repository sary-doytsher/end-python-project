import streamlit as st
from stock_fetcher import get_realtime_price


st.title("Smart Finance Dashboard")
st.write("Welcome to your personal finance and market insights dashboard!")

st.subheader("Live Stock Price Lookup")
ticker_input = st.text_input("Enter a stock ticker (e.g. AAPL):", "AAPL")

@st.cache_data(ttl=60)  # שומר תוצאה ב-cache למשך 60 שניות
def fetch_price(ticker):
    return get_realtime_price(ticker)

if st.button("Fetch Price"):
    try:
        data = get_realtime_price(ticker_input)
        st.metric(label=f"{data['ticker']} Current Price", value=f"{data['current_price']} {data['currency']}")
        st.write(f"Open: {data['open']} | High: {data['day_high']} | Low: {data['day_low']}")
        st.write(f"Previous Close: {data['previous_close']} | Volume: {data['volume']}")
    except ValueError as e:
        st.error(str(e))

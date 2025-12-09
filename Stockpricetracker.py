import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

st.set_page_config(page_title="Stock Price Tracker", layout="wide")

st.title("📈 Real-Time Stock Price Tracker")

ticker = st.text_input("Enter Stock Symbol", "AAPL")

col1, col2 = st.columns(2)

with col1:
    period = st.selectbox("Select Time Period", ["1mo", "3mo", "6mo", "1y", "5y"])

with col2:
    interval = st.selectbox("Select Interval", ["1d", "1wk", "1mo"])

if st.button("Get Stock Data"):
    data = yf.download(ticker, period=period, interval=interval)

    if not data.empty:
        st.subheader(f"{ticker} Stock Summary")

        current_price = data["Close"].iloc[-1]
        change = current_price - data["Close"].iloc[-2]
        percent_change = (change / data["Close"].iloc[-2]) * 100

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Current Price", f"${current_price:.2f}")
        c2.metric("Change", f"{change:.2f}", f"{percent_change:.2f}%")
        c3.metric("High", f"${data['High'].max():.2f}")
        c4.metric("Low", f"${data['Low'].min():.2f}")

        st.subheader("📊 Candlestick Chart")

        fig = go.Figure(data=[go.Candlestick(
            x=data.index,
            open=data["Open"],
            high=data["High"],
            low=data["Low"],
            close=data["Close"]
        )])

        fig.update_layout(xaxis_rangeslider_visible=False)
        st.plotly_chart(fig, use_container_width=True)

    else:
        st.error("Invalid ticker symbol or no data found.")

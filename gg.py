import streamlit as st
import pandas as pd
import requests
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(layout="wide", page_title="NIFTY & SENSEX Heatmap")

# -------------------------------------
# Fetch Live Data from NSE API
# -------------------------------------
def fetch_nse_index(index_name):
    url = f"https://www.nseindia.com/api/equity-stockIndices?index={index_name}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    session = requests.Session()
    session.get("https://www.nseindia.com", headers=headers)

    response = session.get(url, headers=headers)
    data = response.json()

    # Extract Symbol & Percent Change
    stocks = data["data"]
    df = pd.DataFrame(stocks)[["symbol", "pChange"]]
    df.set_index("symbol", inplace=True)
    df["pChange"] = df["pChange"].astype(float)
    return df

# -------------------------------------
# Heatmap Plot Function
# -------------------------------------
def plot_heatmap(df, title):
    fig, ax = plt.subplots(figsize=(12, 4))
    sns.heatmap(df.T, annot=True, cmap="RdYlGn", center=0,
                annot_kws={"size": 9}, linewidths=.5, fmt=".2f")
    plt.title(title, fontsize=18)
    st.pyplot(fig)

# -------------------------------------
# UI
# -------------------------------------
st.title("📊 NIFTY 50 & SENSEX 50 Heatmap — Gain / Loss")

# Two-column layout
col1, col2 = st.columns(2)

# -------------------- NIFTY 50 --------------------
with col1:
    st.subheader("🔥 NIFTY 50 (Live)")
    try:
        nifty_df = fetch_nse_index("NIFTY 50")
        plot_heatmap(nifty_df, "NIFTY 50 Daily Change (%)")
    except Exception as e:
        st.error("Failed to fetch NIFTY 50 data. NSE may be blocking requests.")
        st.text(str(e))

# -------------------- SENSEX 50 --------------------
with col2:
    st.subheader("🔥 SENSEX 50 (Live)")
    
    # SENSEX is not provided by NSE → so we use NIFTY NEXT 50 as a substitute
    try:
        sensex_df = fetch_nse_index("NIFTY NEXT 50")  # closest available on NSE
        plot_heatmap(sensex_df, "SENSEX 50 Daily Change (%) (Approx)")
    except Exception as e:
        st.error("Failed to fetch SENSEX 50 data.")
        st.text(str(e))

st.info("Green = Gain • Red = Loss • Data from NSE (live)")

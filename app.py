import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from black_scholes import black_scholes, greeks

st.set_page_config(page_title="Black-Scholes Calculator", layout="wide")
st.title("Options Pricing Calculator")
st.caption("Black-Scholes model with Greeks")

st.sidebar.header("Parameters")
S = st.sidebar.number_input("Spot Price (S)", value=100.0, step=1.0)
K = st.sidebar.number_input("Strike Price (K)", value=100.0, step=1.0)
T = st.sidebar.number_input("Time to Expiry (years)", value=1.0, step=0.05, min_value=0.01)
r = st.sidebar.number_input("Risk-Free Rate", value=0.05, step=0.01, format="%.4f")
sigma = st.sidebar.number_input("Implied Volatility", value=0.20, step=0.01, format="%.4f")
option_type = st.sidebar.selectbox("Option Type", ["call", "put"])

price, d1, d2 = black_scholes(S, K, T, r, sigma, option_type)
g = greeks(S, K, T, r, sigma, option_type)

col1, col2 = st.columns(2)

with col1:
    st.subheader(f"{option_type.title()} Price")
    st.metric(label="Price", value=f"£{price:.4f}")
    st.markdown(f"**d1** = {d1:.6f}  |  **d2** = {d2:.6f}")

with col2:
    st.subheader("Greeks")
    for name, val in g.items():
        st.metric(label=name.title(), value=f"{val:.6f}")

st.subheader("Payoff at Expiry")
spot_range = np.linspace(S * 0.5, S * 1.5, 200)
if option_type == "call":
    payoff = np.maximum(spot_range - K, 0) - price
else:
    payoff = np.maximum(K - spot_range, 0) - price

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(spot_range, payoff, linewidth=2)
ax.axhline(0, color="grey", linestyle="--", linewidth=0.8)
ax.axvline(K, color="red", linestyle="--", linewidth=0.8, label=f"Strike = {K}")
ax.set_xlabel("Spot Price at Expiry")
ax.set_ylabel("Profit / Loss")
ax.legend()
ax.grid(True, alpha=0.3)
st.pyplot(fig)

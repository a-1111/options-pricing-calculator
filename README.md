# Options Pricing Calculator

Black-Scholes pricing model with full Greeks computation and interactive Streamlit front-end.

## Features
- Call and put pricing via closed-form Black-Scholes
- Greeks: Delta, Gamma, Theta, Vega, Rho
- Interactive parameter adjustment
- Payoff diagram at expiry

## Run Locally
pip install -r requirements.txt
streamlit run app.py

## Background
Built after sitting on the BNP Paribas Rates Options desk — I wanted to understand the mathematics behind what I saw being priced in real time, so I coded it from scratch.
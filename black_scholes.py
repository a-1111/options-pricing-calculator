import numpy as np
from scipy.stats import norm


def black_scholes(S, K, T, r, sigma, option_type="call"):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option_type == "call":
        price = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    else:
        price = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

    return price, d1, d2


def greeks(S, K, T, r, sigma, option_type="call"):
    _, d1, d2 = black_scholes(S, K, T, r, sigma, option_type)

    delta = norm.cdf(d1) if option_type == "call" else norm.cdf(d1) - 1
    gamma = norm.pdf(d1) / (S * sigma * np.sqrt(T))

    theta_common = -(S * norm.pdf(d1) * sigma) / (2 * np.sqrt(T))
    if option_type == "call":
        theta = (theta_common - r * K * np.exp(-r * T) * norm.cdf(d2)) / 365
    else:
        theta = (theta_common + r * K * np.exp(-r * T) * norm.cdf(-d2)) / 365

    vega = S * norm.pdf(d1) * np.sqrt(T) / 100

    if option_type == "call":
        rho = K * T * np.exp(-r * T) * norm.cdf(d2) / 100
    else:
        rho = -K * T * np.exp(-r * T) * norm.cdf(-d2) / 100

    return {
        "delta": round(delta, 6),
        "gamma": round(gamma, 6),
        "theta": round(theta, 6),
        "vega": round(vega, 6),
        "rho": round(rho, 6),
    }


if __name__ == "__main__":
    S, K, T, r, sigma = 100, 100, 1, 0.05, 0.2

    call_price, _, _ = black_scholes(S, K, T, r, sigma, "call")
    put_price, _, _ = black_scholes(S, K, T, r, sigma, "put")

    print(f"Call Price: {call_price:.4f}")
    print(f"Put Price:  {put_price:.4f}")
    print(f"\nCall Greeks: {greeks(S, K, T, r, sigma, 'call')}")
    print(f"Put Greeks:  {greeks(S, K, T, r, sigma, 'put')}")

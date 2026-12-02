"""Closed-form Black-Scholes price for European options."""

import numpy as np
from scipy.stats import norm


def bs_price(S0, K, T, r, sigma, option_type="call"):
    """Price a European option with the Black-Scholes formula.

    Parameters
    ----------
    S0 : float
        Current stock price.
    K : float or np.ndarray
        Strike price(s). Should work with an array of strikes.
    T : float
        Time to expiry in years.
    r : float
        Risk-free interest rate (continuously compounded).
    sigma : float
        Volatility (annualised).
    option_type : {"call", "put"}

    Returns
    -------
    float or np.ndarray
        Option price(s).

    Hints
    -----
    d1 = (ln(S0/K) + (r + sigma^2 / 2) T) / (sigma sqrt(T))
    d2 = d1 - sigma sqrt(T)
    call = S0 N(d1) - K e^(-rT) N(d2)
    put  = K e^(-rT) N(-d2) - S0 N(-d1)
    Use np.log, np.sqrt and np.exp (not math.*) so arrays work.
    """
    raise NotImplementedError("Step 1: implement the Black-Scholes formula")

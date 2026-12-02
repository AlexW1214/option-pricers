"""Monte Carlo pricer for European options under geometric Brownian motion."""

import numpy as np


def mc_price(S0, K, T, r, sigma, option_type="call", n_paths=100_000,
             antithetic=False, seed=None):
    """Price a European option by Monte Carlo simulation.

    Returns
    -------
    price : float
        Estimated option price.
    std_err : float
        Standard error of the estimate.

    Hints
    -----
    - Use rng = np.random.default_rng(seed) and rng.standard_normal(n).
    - Under the risk-neutral measure, the exact solution of GBM is
          S_T = S0 * exp((r - sigma^2 / 2) T + sigma sqrt(T) Z),  Z ~ N(0, 1)
      so you don't need to time-step for a European option.
    - Payoff: max(S_T - K, 0) for a call, max(K - S_T, 0) for a put.
    - Price = e^(-rT) * mean(payoff). Standard error = e^(-rT) * std(payoff) / sqrt(n).
    - Antithetic variates: draw n/2 values of Z, use both Z and -Z, and average
      each pair's payoffs BEFORE computing the standard error (the pairs are
      not independent of each other).
    - No Python loops over paths. Do it all with numpy arrays.
    """
    raise NotImplementedError("Step 2: implement the Monte Carlo pricer")

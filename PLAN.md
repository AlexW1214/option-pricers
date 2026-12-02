# Stage 1 plan

Work through the steps in order. Each step ends with tests passing, so you always know when you're done. Commit to Git after every step.

## Step 0: Setup (an evening)
- [ ] Create a GitHub repo, copy these files in, make your first commit.
- [ ] Create a virtual environment and `pip install -r requirements.txt`.
- [ ] Run `pytest`. Everything fails with `NotImplementedError`. That's expected.

## Step 1: Black-Scholes formula (1–2 evenings)
File: `src/pricers/black_scholes.py`
- [ ] Implement `bs_price` for calls and puts using `scipy.stats.norm.cdf`.
- [ ] Make it work with numpy arrays of strikes, not just single numbers (vectorisation).
- [ ] Tests to pass: `test_bs_call_reference`, `test_bs_put_reference`, `test_put_call_parity`, `test_bs_vectorised`.
- Learn: the formula itself, d1 and d2, and why put-call parity must hold.

## Step 2: Monte Carlo (2–3 evenings)
File: `src/pricers/monte_carlo.py`
- [ ] Implement `mc_price`: simulate the terminal price S_T directly using the exact GBM solution (no time-stepping needed for European options).
- [ ] Return both the price and its standard error.
- [ ] Add antithetic variates (use Z and -Z) and compare the standard errors.
- [ ] Tests to pass: `test_mc_matches_bs`, `test_mc_antithetic_reduces_error`.
- Learn: risk-neutral pricing, discounting, the standard error of a sample mean.

## Step 3: Crank-Nicolson finite differences (1 week, the hardest step)
File: `src/pricers/finite_difference.py`
- [ ] Set up a grid in stock price S (0 to ~4K) and time.
- [ ] Apply the payoff at expiry, then step backwards in time to t = 0.
- [ ] Use boundary conditions: V = 0 at S = 0 for a call, V ≈ S − K·e^(−r·τ) at large S.
- [ ] Solve the tridiagonal system each step with `scipy.linalg.solve_banded`.
- [ ] Interpolate the grid to get the price at S0.
- [ ] Tests to pass: `test_fd_matches_bs_call`, `test_fd_matches_bs_put`.
- Tip: get an explicit scheme working first (simpler, but unstable for big time steps). Then upgrade to Crank-Nicolson. Showing the explicit scheme blowing up is a great plot in itself.

## Step 4: Convergence analysis (2–3 evenings)
File: `scripts/convergence.py`
- [ ] Plot FD error vs. number of grid points on log-log axes and measure the slope.
- [ ] Plot MC error vs. number of paths on log-log axes (slope should be about −0.5), with and without antithetic variates.
- [ ] Save figures into `figures/`.

## Step 5: Write it up (1–2 evenings)
- [ ] Fill in the TODOs in `README.md`: results plots, short maths section, limitations.
- [ ] Clean up code, add docstrings, make sure `pytest` passes.
- [ ] Pin the repo on your GitHub profile.

## Then: Stage 2
Download real options data with `yfinance`, back out implied volatility with `scipy.optimize.brentq` using your `bs_price`, and plot the volatility smile.

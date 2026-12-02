# Option Pricing: Three Methods, Cross-Checked

> Stage 1 of a project on volatility surfaces. Prices European options three independent ways and shows they agree, with convergence and error analysis.

## Overview

| Method | Idea | File |
|---|---|---|
| Black-Scholes formula | Closed-form solution, used as the ground truth | `src/pricers/black_scholes.py` |
| Finite differences (Crank-Nicolson) | Solve the Black-Scholes PDE on a grid, like a heat equation | `src/pricers/finite_difference.py` |
| Monte Carlo | Simulate many price paths under geometric Brownian motion and average the payoff | `src/pricers/monte_carlo.py` |

## Results

_TODO: add your convergence plots here once `scripts/convergence.py` works._

- Finite-difference error vs. grid size (expect second-order convergence for Crank-Nicolson)
- Monte Carlo error vs. number of paths (expect error ~ 1/sqrt(N)), with and without antithetic variates

## Setup

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest                          # all tests should pass once you've implemented the pricers
python scripts/convergence.py   # makes the plots in figures/
```

## The maths

_TODO: write a short section explaining the Black-Scholes PDE, the change of variables to the heat equation, and why Monte Carlo works (risk-neutral pricing). Keep it brief and use LaTeX where GitHub supports it._

## Limitations and next steps

_TODO: e.g. constant volatility is unrealistic, which motivates stage 2 (implied volatility from real market data)._

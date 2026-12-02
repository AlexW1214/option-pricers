"""Tests for the three pricers. Run with `pytest` from the project root."""

import numpy as np
import pytest

from pricers import bs_price, mc_price, fd_price

# Standard test case: at-the-money, 1 year, 5% rate, 20% vol
PARAMS = dict(S0=100.0, K=100.0, T=1.0, r=0.05, sigma=0.2)
CALL_REF = 10.4506  # known textbook value
PUT_REF = 5.5735


# ---------- Step 1: Black-Scholes ----------

def test_bs_call_reference():
    assert bs_price(**PARAMS, option_type="call") == pytest.approx(CALL_REF, abs=1e-3)


def test_bs_put_reference():
    assert bs_price(**PARAMS, option_type="put") == pytest.approx(PUT_REF, abs=1e-3)


def test_put_call_parity():
    # C - P = S0 - K e^(-rT) must hold for any parameters
    p = dict(S0=87.0, K=95.0, T=0.5, r=0.03, sigma=0.35)
    c = bs_price(**p, option_type="call")
    put = bs_price(**p, option_type="put")
    assert c - put == pytest.approx(p["S0"] - p["K"] * np.exp(-p["r"] * p["T"]), abs=1e-8)


def test_bs_vectorised():
    strikes = np.array([80.0, 100.0, 120.0])
    prices = bs_price(100.0, strikes, 1.0, 0.05, 0.2, option_type="call")
    assert prices.shape == (3,)
    assert np.all(np.diff(prices) < 0)  # call prices fall as strike rises


# ---------- Step 2: Monte Carlo ----------

def test_mc_matches_bs():
    price, se = mc_price(**PARAMS, option_type="call", n_paths=200_000, seed=42)
    assert abs(price - CALL_REF) < 3 * se  # within 3 standard errors


def test_mc_antithetic_reduces_error():
    _, se_plain = mc_price(**PARAMS, n_paths=100_000, antithetic=False, seed=1)
    _, se_anti = mc_price(**PARAMS, n_paths=100_000, antithetic=True, seed=1)
    assert se_anti < se_plain


# ---------- Step 3: Finite differences ----------

def test_fd_matches_bs_call():
    assert fd_price(**PARAMS, option_type="call") == pytest.approx(CALL_REF, abs=1e-2)


def test_fd_matches_bs_put():
    assert fd_price(**PARAMS, option_type="put") == pytest.approx(PUT_REF, abs=1e-2)

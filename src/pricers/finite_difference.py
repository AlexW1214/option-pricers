"""Crank-Nicolson finite-difference solver for the Black-Scholes PDE."""

import numpy as np
from scipy.linalg import solve_banded


def fd_price(S0, K, T, r, sigma, option_type="call", n_space=200,
             n_time=200, S_max_mult=4.0):
    """Price a European option by solving the Black-Scholes PDE.

    The PDE, in time-to-expiry tau = T - t, is

        dV/dtau = 0.5 sigma^2 S^2 d2V/dS2 + r S dV/dS - r V

    which is a diffusion (heat) equation with extra drift and decay terms.

    Parameters
    ----------
    n_space : int
        Number of grid intervals in S.
    n_time : int
        Number of time steps.
    S_max_mult : float
        Grid runs from S = 0 to S = S_max_mult * K.

    Hints
    -----
    1. Grid: S = np.linspace(0, S_max, n_space + 1), dt = T / n_time.
    2. Initial condition (tau = 0): the payoff at expiry.
    3. For interior points j, the discretised operator has coefficients
           a_j = 0.5 dt (sigma^2 j^2 - r j)     (multiplies V[j-1])
           b_j = -dt (sigma^2 j^2 + r)          (multiplies V[j])
           c_j = 0.5 dt (sigma^2 j^2 + r j)     (multiplies V[j+1])
       Crank-Nicolson averages the explicit and implicit steps:
           (I - L/2) V_new = (I + L/2) V_old
       where L is the tridiagonal matrix built from a, b, c.
    4. Boundaries at each step:
           call: V(0) = 0,                 V(S_max) = S_max - K e^(-r tau)
           put:  V(0) = K e^(-r tau),      V(S_max) = 0
    5. Solve each step with solve_banded((1, 1), ab, rhs). Read its docs
       carefully to see how the bands are laid out in `ab`.
    6. Return np.interp(S0, S, V) at the final step.

    Start with an explicit scheme (V_new = (I + L) V_old) to check your
    coefficients, then switch to Crank-Nicolson.
    """
    raise NotImplementedError("Step 3: implement the Crank-Nicolson solver")

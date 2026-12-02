"""Step 4: convergence plots. Run from the project root:
    python scripts/convergence.py
"""

import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(exist_ok=True)

from pricers import bs_price, mc_price, fd_price  # noqa: E402

PARAMS = dict(S0=100.0, K=100.0, T=1.0, r=0.05, sigma=0.2)


def fd_convergence():
    """Plot |FD price - BS price| against grid size on log-log axes.

    TODO:
    - Loop over grid sizes, e.g. n = [25, 50, 100, 200, 400, 800]
      (use the same n for n_space and n_time).
    - Compute the absolute error against bs_price for each.
    - Plot on log-log axes, fit a straight line with np.polyfit to
      log(n) vs log(error), and put the slope in the legend.
    - Save to FIG_DIR / "fd_convergence.png".
    """
    raise NotImplementedError


def mc_convergence():
    """Plot Monte Carlo standard error against number of paths.

    TODO:
    - Loop over n_paths, e.g. 10**np.arange(2, 7).
    - Record the standard error with and without antithetic variates.
    - Plot both on log-log axes alongside a reference line ~ 1/sqrt(N).
    - Save to FIG_DIR / "mc_convergence.png".
    """
    raise NotImplementedError


if __name__ == "__main__":
    fd_convergence()
    mc_convergence()
    print(f"Figures saved to {FIG_DIR}")

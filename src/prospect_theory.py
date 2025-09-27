"""
Prospect Theory value and weighting functions.
Week 1 build: value function with loss aversion ~2.0.
"""
from __future__ import annotations
import numpy as np

def value(x, alpha: float = 0.88, beta: float = 0.88, lam: float = 2.0):
    """
    Prospect Theory value function (Kahneman & Tversky, 1979; Tversky & Kahneman, 1992).
        v(x) =  x**alpha                  if x >= 0
        v(x) = -lam * ((-x)**beta)        if x < 0

    Parameters
    ----------
    x : float or array-like
        Outcome(s).
    alpha : float in (0,1)
        Curvature for gains (concave when 0<alpha<1).
    beta : float in (0,1)
        Curvature for losses (convex when 0<beta<1).
    lam : float > 1
        Loss aversion coefficient (λ). Typical empirical ~2.0–2.5.

    Returns
    -------
    numpy.ndarray or float
        Value(s) transformed by prospect value function.
    """
    x = np.asarray(x, dtype=float)
    v = np.empty_like(x, dtype=float)
    gains = x >= 0
    losses = ~gains
    v[gains]  = np.power(x[gains], alpha)
    v[losses] = -lam * np.power(-x[losses], beta)
    return v if v.ndim else float(v)

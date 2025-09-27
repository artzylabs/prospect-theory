import numpy as np
from src.prospect_theory import value

def test_zero_is_zero():
    assert value(0.0) == 0.0

def test_concave_for_gains():
    # v(2) should be less than 2*v(1) for concavity (with alpha<1)
    v1 = value(1.0)
    v2 = value(2.0)
    assert v2 < 2 * v1

def test_convex_for_losses():
    # For losses: |v(-2)| should be less than 2*|v(-1)| when beta<1 (convex)
    v1 = abs(value(-1.0))
    v2 = abs(value(-2.0))
    assert v2 < 2 * v1

def test_loss_aversion():
    # Same magnitude gain and loss: loss should loom larger
    gain = value(1.0, lam=2.0)
    loss = value(-1.0, lam=2.0)
    assert abs(loss) > abs(gain)

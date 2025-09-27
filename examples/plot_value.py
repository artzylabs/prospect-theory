import numpy as np
import matplotlib.pyplot as plt
from src.prospect_theory import value

alpha = 0.65
beta  = 0.65
lam   = 3.0

xs = np.linspace(-10, 10, 500)
ys = value(xs, alpha=alpha, beta=beta, lam=lam)

plt.figure()
plt.plot(xs, ys)
plt.title(f"Prospect Theory Value Function (α={alpha}, β={beta}, λ={lam})")
plt.xlabel("Outcome x")
plt.ylabel("Value v(x)")
plt.grid(True)
plt.tight_layout()
plt.show()
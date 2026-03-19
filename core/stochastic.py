"""
Stochastic process utilities (to be implemented).

Intended scope: e.g. Brownian motion generation and other basic building blocks
for continuous-time stochastic processes.

Mathematical reference (standard Brownian motion \( (W_t)_{t \geq 0} \)):
- \( W_0 = 0 \) a.s., independent increments, \( W_t - W_s \sim \mathcal{N}(0, t-s) \),
  continuous paths. Equivalently \( dW_t \) with \( (dW_t)^2 = dt \) (quadratic variation).
"""

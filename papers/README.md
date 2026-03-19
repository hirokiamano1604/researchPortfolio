# Papers

Implementations of models and algorithms from **academic papers** (e.g. option pricing, stochastic volatility, optimal stopping).

## Structure (per paper)

Each paper gets its own subdirectory with:

- **`README.md`**: Paper reference, main results, and LaTeX definitions of the model (e.g. SDEs, payoff formulas).
- **`src/`**: Python modules implementing the logic (type hints, docstrings, unit-testable).
- **`notebooks/`**: Jupyter notebooks that import from `src/` and optionally `core/` for replication plots and numerical checks.

## Example (placeholder)

```
papers/
  some_paper_2020/
    README.md    # Title, authors, and \( dS_t = \ldots \), \( V(t,x) = \ldots \)
    src/
      __init__.py
      model.py
    notebooks/
      figure_1_replication.ipynb
```

Add subdirectories here as you implement new papers.

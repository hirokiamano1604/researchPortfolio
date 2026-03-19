# Projects

Data-driven validation, backtests, and applied experiments (e.g. **Kaggle**, proprietary datasets, or live market data). These projects typically combine:

- Modules from **`core/`** (e.g. Brownian motion, basic statistics).
- Implementations from **`courseworks/`** or **`papers/`** (e.g. GBM, Markov chains).

## Structure (per project)

Each project subdirectory should contain:

- **`README.md`**: Objective, data source, and how it uses this repository’s modules.
- **`src/`** (optional): Project-specific logic; prefer reusing `core/` and courseworks/papers when possible.
- **`notebooks/`** or **`scripts/`**: Runs, visualizations, and reports.

Avoid committing large raw datasets; document where to obtain data and use `.gitignore` for local data files.

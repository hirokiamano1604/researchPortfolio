# Quantitative Research Portfolio

A scalable Python repository for implementing and visualizing **pure mathematics**, **stochastic processes**, and **toy models from academic papers**, following software engineering best practices. Intended as a portfolio for graduate school applications (Mathematical Finance) and quantitative finance interviews.

## Purpose

- **Math-first implementation**: Translate theoretical results (e.g., from courses and papers) into well-tested, modular Python code.
- **Separation of concerns**: All logic lives in `.py` modules; Jupyter notebooks are used only for invocation, visualization, and verification.
- **Documentation**: Every module and project documents the underlying mathematics in LaTeX where applicable.

## Repository Structure

| Directory | Description |
|-----------|-------------|
| **`core/`** | Shared mathematical and statistical utilities (e.g., Brownian motion generation, common distributions). Reusable across courseworks, papers, and projects. |
| **`courseworks/`** | Course-driven implementations (e.g., UC Berkeley Stochastic Processes). Each subdirectory contains a `README.md` (with LaTeX definitions), `src/` (logic), and `notebooks/` (visualization and checks). |
| **`papers/`** | Implementations of models and algorithms from academic papers. Each paper gets its own subdirectory with the same pattern: README + src + notebooks. |
| **`projects/`** | Data-driven validation (e.g., Kaggle), backtests, or applied experiments that combine modules from `core/` and courseworks/papers. |

## Conventions

- **Type hints** and **Google-style docstrings** are required for all public functions and classes.
- **LaTeX** in READMEs and docstrings: define processes and key formulas (e.g. \( dS_t = \mu S_t \, dt + \sigma S_t \, dW_t \)).
- **No logic in notebooks**: Notebooks import from `src/` and use those modules for plotting and verification only.

## Getting Started

```bash
python -m venv .venv
source .venv/bin/activate   # or: .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

Run notebooks from the repository root so that `core/` and course-specific `src/` paths resolve correctly (or add the repo root to `PYTHONPATH`).

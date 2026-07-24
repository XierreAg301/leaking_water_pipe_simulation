# Repository Guidelines

## Project Structure & Module Organization

- `ThermoDynamics.py` is the current simulation entry point. It builds a one-dimensional spatial grid, advances temperatures with an explicit finite-difference update, and prints the resulting NumPy matrix.
- `README.md` contains the project summary; update it when usage or model assumptions change.
- Add reusable simulation logic under a lowercase module such as `water_treatment/thermal.py`.
- Put automated tests in `tests/`, mirroring module names (for example, `tests/test_thermal.py`).
- Keep generated plots, datasets, virtual environments, and `__pycache__/` out of version control.

## Setup, Run, and Development Commands

Use Python 3 with a local virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install numpy
python ThermoDynamics.py
```

- `python -m py_compile ThermoDynamics.py` performs a fast syntax check.
- `python -m compileall .` checks every Python module in the repository.
- There is no packaging or build step yet. If dependencies grow, add and maintain a dependency manifest rather than relying on undocumented global packages.

## Coding Style & Naming Conventions

- Follow PEP 8: four-space indentation, spaces around operators, and lines near 88 characters where practical.
- Use `snake_case` for modules, functions, and variables; use `PascalCase` for classes and `UPPER_SNAKE_CASE` for true constants.
- Preserve `ThermoDynamics.py` as the entry point unless a coordinated rename updates documentation and callers.
- Extract calculations into small functions instead of expanding top-level script logic. Prefer descriptive names and document units in names or docstrings.

## Testing Guidelines

- No automated test framework or coverage threshold is currently configured.
- New tests should use `pytest`, follow the `test_*.py` naming pattern, and cover boundary nodes, initial conditions, matrix shape, and numerical results with `numpy.testing`.
- Run all tests with `python -m pytest -q`; run one file with `python -m pytest tests/test_thermal.py -q`.

## Commit & Pull Request Guidelines

- Git history currently contains only `Initial commit`; use short, imperative subjects such as `Add thermal boundary tests`.
- Keep commits focused and include tests or documentation with behavioral changes.
- Pull requests should explain the model change, assumptions and units, validation performed, and any output differences. Link related issues and include plots or console output when results change.

## Commit Attribution

- AI-authored commits must include `Co-Authored-By: <model name> <noreply@example.com>` using the agent’s own identity.

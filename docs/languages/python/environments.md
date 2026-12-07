---
tags:
  - notes
  - languages
  - python
---

# Python Environments

One isolated environment per project. Install: [Ubuntu setup → Python](../../os/ubuntu/setup.md#python).

Pick one tool per project.

=== "venv + pip"

    Built in. No extra install.

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip

    pip install fastapi
    pip freeze > requirements.txt
    pip install -r requirements.txt
    pip list
    pip show fastapi

    deactivate
    rm -rf .venv          # remove env
    ```

=== "uv (recommended)"

    Fast. Manages venv, lock file and Python versions.

    ```bash
    uv init my-project && cd my-project
    uv add fastapi                 # add dependency (creates .venv)
    uv add --dev pytest ruff       # dev dependency
    uv remove fastapi
    uv sync                        # install from lock file
    uv lock --upgrade && uv sync   # upgrade all
    uv run python main.py          # run inside env, no activate
    uv python install 3.12         # install another Python
    ```

=== "Poetry (optional)"

    ```bash
    poetry new my-project          # or: poetry init (existing folder)
    poetry add fastapi
    poetry add --group dev pytest
    poetry install
    poetry run python main.py
    eval $(poetry env activate)    # Poetry 2.x; "poetry shell" removed
    ```

## Related

- [Python cheat sheet](cheat-sheet.md)
- [FastAPI](../../backend/fastapi/cheat-sheet.md)

# AGENTS.md

Instructions for any AI agent or new contributor working on this repository.

## What this project is

NutriTrak is a Python terminal (TUI) app, built with Textual, that tracks daily
calories per meal and water intake against user-set goals.

## Setup and running

- Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/).
- Install: `uv sync`
- Run the app: `uv run nutritrak`

## Running the tests

- `uv run pytest` (must pass before every commit)

## Where things live

| Path | Purpose |
| --- | --- |
| `src/nutritrak/models.py` | Data classes (`Goals`, `DayLog`) and math (`remaining`, `percent`) |
| `src/nutritrak/validation.py` | `parse_amount`, which turns typed text into a safe whole number |
| `src/nutritrak/storage.py` | Reading and writing JSON files under the data folder |
| `src/nutritrak/app.py` | The Textual screens. UI only |
| `src/nutritrak/__main__.py` | Entry point |
| `tests/` | pytest tests, one file per module |

## Conventions

- Keep business logic out of `app.py`. New logic goes in `models.py`,
  `validation.py`, or `storage.py` and gets a test.
- Python style: type hints on functions, `snake_case` names, short docstrings.
- Tests must never touch the real data folder. Use pytest's `tmp_path` and pass
  it as `base`, or set `NUTRITRAK_HOME` with `monkeypatch`.
- Commit messages: `type: short description` (for example `feat:`, `fix:`,
  `test:`, `docs:`, `ci:`, `chore:`). One logical change per commit.

## Do not change without asking

- The JSON file layout (`goals/*.json`, `logs/<year>/<month>/<date>.json`) and
  key names. Changing them breaks existing users' saved data.
- The CI workflow in `.github/workflows/tests.yml` must keep running the full
  test suite on every push to `main`.
- `AI_USAGE.md` is a personal record of the author's AI use. Do not edit it.
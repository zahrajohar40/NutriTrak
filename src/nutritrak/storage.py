"""Saving and loading NutriTrak data as JSON files.

Layout on disk (under ~/.nutritrak by default):
    goals/calories.json
    goals/water.json
    logs/<year>/<month>/<year>-<month>-<day>.json
"""

import json
import os
from datetime import date
from pathlib import Path

from .models import MEALS, DayLog, Goals


def data_dir() -> Path:
    """Where data lives. Set NUTRITRAK_HOME to use a different folder."""
    override = os.environ.get("NUTRITRAK_HOME")
    return Path(override) if override else Path.home() / ".nutritrak"


def log_path(day: date, base: Path | None = None) -> Path:
    base = base or data_dir()
    return base / "logs" / f"{day.year:04d}" / f"{day.month:02d}" / f"{day.isoformat()}.json"


def goals_path(name: str, base: Path | None = None) -> Path:
    base = base or data_dir()
    return base / "goals" / f"{name}.json"


def _read_json(path: Path) -> dict | None:
    """Return the file's contents, or None if missing or damaged."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def _write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def _clean_int(value: object, default: int, minimum: int) -> int:
    """Use `value` only if it is a real whole number >= minimum."""
    if isinstance(value, int) and not isinstance(value, bool) and value >= minimum:
        return value
    return default


def save_log(log: DayLog, base: Path | None = None) -> None:
    data = {"date": log.day.isoformat(), "meals": log.meals, "water": log.water}
    _write_json(log_path(log.day, base), data)


def load_log(day: date, base: Path | None = None) -> DayLog:
    """Load a day's log. Missing or damaged files give an empty log."""
    log = DayLog(day=day)
    data = _read_json(log_path(day, base))
    if data is None:
        return log
    meals = data.get("meals")
    if isinstance(meals, dict):
        for meal in MEALS:
            log.meals[meal] = _clean_int(meals.get(meal), 0, minimum=0)
    log.water = _clean_int(data.get("water"), 0, minimum=0)
    return log


def save_goals(goals: Goals, base: Path | None = None) -> None:
    _write_json(goals_path("calories", base), {"daily_goal": goals.calories})
    _write_json(goals_path("water", base), {"daily_goal": goals.water, "unit": "cups"})


def load_goals(base: Path | None = None) -> Goals:
    """Load goals. Missing, damaged, or non-positive values use the defaults."""
    defaults = Goals()
    calories = _read_json(goals_path("calories", base)) or {}
    water = _read_json(goals_path("water", base)) or {}
    return Goals(
        calories=_clean_int(calories.get("daily_goal"), defaults.calories, minimum=1),
        water=_clean_int(water.get("daily_goal"), defaults.water, minimum=1),
    )
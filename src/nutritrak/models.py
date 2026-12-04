"""Plain data and math for NutriTrak. No file or screen code lives here."""

from dataclasses import dataclass, field
from datetime import date

MEALS = ("breakfast", "lunch", "dinner", "snacks")


@dataclass
class Goals:
    """The user's daily targets."""

    calories: int = 2000
    water: int = 8  # cups


def _empty_meals() -> dict[str, int]:
    return {meal: 0 for meal in MEALS}


@dataclass
class DayLog:
    """Everything eaten and drunk on one day."""

    day: date
    meals: dict[str, int] = field(default_factory=_empty_meals)
    water: int = 0

    def total_calories(self) -> int:
        return sum(self.meals.values())


def remaining(goal: int, consumed: int) -> int:
    """Goal minus consumed. Negative means the user is over the goal."""
    return goal - consumed


def percent(consumed: int, goal: int) -> int:
    """Percent of the goal reached, from 0 to 100. A goal of 0 gives 0."""
    if goal <= 0:
        return 0
    return min(100, round(consumed / goal * 100))
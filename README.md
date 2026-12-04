# NutriTrak

A simple terminal app for tracking daily food intake.

NutriTrak gives you one screen with a calorie box for each meal (breakfast,
lunch, dinner, snacks) and a water box. A panel beside them shows your totals
against your daily goals with progress bars, updating as you type. Everything
is saved automatically as small JSON files, so your numbers are still there
the next time you open it.

It is built for people who want a quick, no-account way to see how today is
going without opening a full nutrition app.

## Installation

You need [Git](https://git-scm.com/) and [uv](https://docs.astral.sh/uv/).

1. Clone the repository:
   ```
   git clone https://github.com/zahrajohar40/nutritrak.git
   cd nutritrak
   ```
2. Install dependencies (uv installs Python packages into a local `.venv`):
   ```
   uv sync
   ```

## Usage

Start the app:

```
uv run nutritrak
```

| Key | Action |
| --- | --- |
| Tab / Shift+Tab | Move between boxes |
| F2 | Open the goals screen |
| Esc | Close the goals screen without saving |
| Ctrl+Q | Quit |

Expected result: a screen with a MEALS panel on the left and a TODAY panel on
the right. Typing `350` in Breakfast makes the right panel show
`Calories 350 / 2000` and fills the bar to 18%.

## Examples

**1. Log a day.** Type `350` for Breakfast, `600` for Lunch, `500` for Dinner,
and `5` for Water. The right panel shows `Calories 1450 / 2000`,
`Remaining: 550 cal`, and `Water 5 / 8 cups`.

**2. Change your goals.** Press F2, set the calorie goal to `1800` and the
water goal to `10`, and click Save. The bars and "Remaining" line update at once.

**3. Use a different data folder.** In PowerShell:
```
$env:NUTRITRAK_HOME = "C:\temp\nutritrak-demo"
uv run nutritrak
```

## Where your data is stored

By default in `~/.nutritrak/`:

```
goals/calories.json
goals/water.json
logs/2026/12/2026-12-04.json
```

## Running the tests

```
uv run pytest
```

## Known limitations and future ideas

- Only shows today; there is no way yet to view or edit past days.
- Calories only (no protein, carbs, or fat).
- Water is counted in whole cups.
- Ideas: day navigation, a 7-day summary, a food name list per meal.
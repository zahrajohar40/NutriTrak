"""The NutriTrak terminal screen. Business logic lives in the other modules."""

from datetime import date

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.screen import ModalScreen
from textual.widgets import Button, Footer, Header, Input, Label, ProgressBar

from .models import MEALS, Goals, percent, remaining
from .storage import load_goals, load_log, save_goals, save_log
from .validation import MAX_CALORIES, MAX_WATER, ValidationError, parse_amount


class GoalsScreen(ModalScreen):
    """A pop-up for editing the daily goals."""

    BINDINGS = [Binding("escape", "cancel", "Cancel")]

    def __init__(self, goals: Goals) -> None:
        super().__init__()
        self._goals = goals

    def compose(self) -> ComposeResult:
        with Vertical(id="goals-dialog"):
            yield Label("Set your daily goals", classes="title")
            yield Label("Calorie goal")
            yield Input(value=str(self._goals.calories), id="goal-calories")
            yield Label("Water goal (cups)")
            yield Input(value=str(self._goals.water), id="goal-water")
            yield Label("", id="goal-error")
            with Horizontal():
                yield Button("Save", id="save", variant="success")
                yield Button("Cancel", id="cancel")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "save":
            self._save()
        else:
            self.dismiss(None)

    def action_cancel(self) -> None:
        self.dismiss(None)

    def _save(self) -> None:
        error = self.query_one("#goal-error", Label)
        try:
            calories = parse_amount(self.query_one("#goal-calories", Input).value, MAX_CALORIES)
            water = parse_amount(self.query_one("#goal-water", Input).value, MAX_WATER)
        except ValidationError as exc:
            error.update(f"Error: {exc}")
            return
        if calories == 0 or water == 0:
            error.update("Error: goals must be greater than 0")
            return
        self.dismiss(Goals(calories=calories, water=water))


class NutriTrakApp(App):
    TITLE = "NutriTrak"

    BINDINGS = [
        Binding("f2", "edit_goals", "Goals"),
        Binding("ctrl+q", "quit", "Quit"),
    ]

    CSS = """
    #main { height: 1fr; }
    #meals-panel, #summary-panel {
        width: 1fr;
        border: round $primary;
        padding: 1 2;
    }
    .title { text-style: bold; margin-bottom: 1; }
    .row { height: 3; }
    .row-label { width: 16; padding-top: 1; }
    #error, #goal-error { color: $error; }
    GoalsScreen { align: center middle; }
    #goals-dialog {
        width: 50;
        height: auto;
        border: round $accent;
        background: $surface;
        padding: 1 2;
    }
    #goals-dialog Horizontal { height: auto; }
    """

    def __init__(self) -> None:
        super().__init__()
        self.current_day = date.today()
        self.goals = load_goals()
        self.day_log = load_log(self.current_day)
        self._inputs_ready = False

    def compose(self) -> ComposeResult:
        yield Header()
        with Horizontal(id="main"):
            with Vertical(id="meals-panel"):
                yield Label("MEALS (calories)", classes="title")
                for meal in MEALS:
                    amount = self.day_log.meals[meal]
                    with Horizontal(classes="row"):
                        yield Label(meal.capitalize(), classes="row-label")
                        yield Input(
                            value=str(amount) if amount else "",
                            placeholder="0",
                            id=f"meal-{meal}",
                        )
                with Horizontal(classes="row"):
                    yield Label("Water (cups)", classes="row-label")
                    yield Input(
                        value=str(self.day_log.water) if self.day_log.water else "",
                        placeholder="0",
                        id="water",
                    )
                yield Label("", id="error")
            with Vertical(id="summary-panel"):
                yield Label("TODAY", classes="title")
                yield Label("", id="cal-text")
                yield ProgressBar(total=100, show_eta=False, id="cal-bar")
                yield Label("", id="water-text")
                yield ProgressBar(total=100, show_eta=False, id="water-bar")
                yield Label("", id="remaining")
        yield Footer()

    def on_mount(self) -> None:
        self.sub_title = self.current_day.isoformat()
        self._inputs_ready = True
        self.refresh_summary()

    def on_input_changed(self, event: Input.Changed) -> None:
        # Ignore the goals pop-up's inputs and anything before startup finishes.
        if not self._inputs_ready or not (event.input.id or "").startswith(("meal-", "water")):
            return
        self._update_from_inputs()

    def _update_from_inputs(self) -> None:
        error = ""
        for meal in MEALS:
            text = self.query_one(f"#meal-{meal}", Input).value
            try:
                self.day_log.meals[meal] = parse_amount(text, MAX_CALORIES)
            except ValidationError as exc:
                error = f"{meal.capitalize()}: {exc}"
        try:
            self.day_log.water = parse_amount(self.query_one("#water", Input).value, MAX_WATER)
        except ValidationError as exc:
            error = f"Water: {exc}"
        self.query_one("#error", Label).update(error)
        save_log(self.day_log)
        self.refresh_summary()

    def refresh_summary(self) -> None:
        total = self.day_log.total_calories()
        water = self.day_log.water
        self.query_one("#cal-text", Label).update(f"Calories  {total} / {self.goals.calories}")
        self.query_one("#cal-bar", ProgressBar).update(
            total=100, progress=percent(total, self.goals.calories)
        )
        self.query_one("#water-text", Label).update(f"Water  {water} / {self.goals.water} cups")
        self.query_one("#water-bar", ProgressBar).update(
            total=100, progress=percent(water, self.goals.water)
        )
        left = remaining(self.goals.calories, total)
        if left >= 0:
            message = f"Remaining: {left} cal"
        else:
            message = f"Over goal by {-left} cal"
        self.query_one("#remaining", Label).update(message)

    def action_edit_goals(self) -> None:
        def handle_result(result: Goals | None) -> None:
            if result is not None:
                self.goals = result
                save_goals(result)
                self.refresh_summary()

        self.push_screen(GoalsScreen(self.goals), handle_result)
from datetime import date

from nutritrak import storage
from nutritrak.models import DayLog, Goals

DAY = date(2026, 12, 4)


def test_log_path_uses_year_and_month_folders(tmp_path):
    expected = tmp_path / "logs" / "2026" / "12" / "2026-12-04.json"
    assert storage.log_path(DAY, tmp_path) == expected


def test_goals_path_uses_goals_folder(tmp_path):
    expected = tmp_path / "goals" / "calories.json"
    assert storage.goals_path("calories", tmp_path) == expected


def test_save_creates_subfolders(tmp_path):
    storage.save_log(DayLog(day=DAY), tmp_path)
    assert storage.log_path(DAY, tmp_path).exists()


def test_log_round_trip(tmp_path):
    log = DayLog(day=DAY)
    log.meals["lunch"] = 600
    log.water = 5
    storage.save_log(log, tmp_path)
    loaded = storage.load_log(DAY, tmp_path)
    assert loaded.meals["lunch"] == 600
    assert loaded.water == 5


def test_missing_log_gives_empty_log(tmp_path):
    loaded = storage.load_log(DAY, tmp_path)
    assert loaded.total_calories() == 0
    assert loaded.water == 0


def test_corrupted_log_gives_empty_log(tmp_path):
    path = storage.log_path(DAY, tmp_path)
    path.parent.mkdir(parents=True)
    path.write_text("{this is not json", encoding="utf-8")
    assert storage.load_log(DAY, tmp_path).total_calories() == 0


def test_bad_values_in_log_are_replaced_with_zero(tmp_path):
    path = storage.log_path(DAY, tmp_path)
    path.parent.mkdir(parents=True)
    path.write_text(
        '{"meals": {"lunch": "lots", "dinner": -5, "breakfast": 300}, "water": "x"}',
        encoding="utf-8",
    )
    loaded = storage.load_log(DAY, tmp_path)
    assert loaded.meals["lunch"] == 0
    assert loaded.meals["dinner"] == 0
    assert loaded.meals["breakfast"] == 300
    assert loaded.water == 0


def test_goals_round_trip(tmp_path):
    storage.save_goals(Goals(calories=1800, water=10), tmp_path)
    loaded = storage.load_goals(tmp_path)
    assert loaded.calories == 1800
    assert loaded.water == 10


def test_missing_goals_give_defaults(tmp_path):
    assert storage.load_goals(tmp_path) == Goals()


def test_zero_goal_in_file_falls_back_to_default(tmp_path):
    path = storage.goals_path("calories", tmp_path)
    path.parent.mkdir(parents=True)
    path.write_text('{"daily_goal": 0}', encoding="utf-8")
    assert storage.load_goals(tmp_path).calories == Goals().calories


def test_nutritrak_home_overrides_data_dir(tmp_path, monkeypatch):
    monkeypatch.setenv("NUTRITRAK_HOME", str(tmp_path))
    assert storage.data_dir() == tmp_path
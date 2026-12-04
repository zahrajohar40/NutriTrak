from datetime import date

from nutritrak.models import DayLog, percent, remaining


def test_new_log_is_empty():
    log = DayLog(day=date(2026, 12, 4))
    assert log.total_calories() == 0
    assert log.water == 0


def test_total_calories_sums_all_meals():
    log = DayLog(day=date(2026, 12, 4))
    log.meals.update({"breakfast": 350, "lunch": 600, "dinner": 500, "snacks": 50})
    assert log.total_calories() == 1500


def test_logs_do_not_share_meal_dictionaries():
    a = DayLog(day=date(2026, 12, 4))
    b = DayLog(day=date(2026, 12, 5))
    a.meals["lunch"] = 999
    assert b.meals["lunch"] == 0


def test_remaining_when_under_goal():
    assert remaining(2000, 1500) == 500


def test_remaining_is_negative_when_over_goal():
    assert remaining(2000, 2300) == -300


def test_percent_halfway():
    assert percent(1000, 2000) == 50


def test_percent_is_capped_at_100():
    assert percent(3000, 2000) == 100


def test_percent_with_zero_goal_does_not_crash():
    assert percent(100, 0) == 0
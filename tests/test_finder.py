import pytest
from finder import most_active_cookies, DateNotFoundError

def test_returns_days_cookies():
    store = {'2018-12-09': ['AtY0laUfhglK3lC7', 'SAZuXPGUrfbcn5UA', '5UAVanZf6UtGyKVS', 'AtY0laUfhglK3lC7'], '2018-12-08': ['SAZuXPGUrfbcn5UA', '4sMM2LxV07bPJzwf', 'fbcn5UAVanZf6UtG'], '2018-12-07': ['4sMM2LxV07bPJzwf']}

    day = '2018-12-08'

    result = most_active_cookies(store, day)

    assert result == ["SAZuXPGUrfbcn5UA", "4sMM2LxV07bPJzwf", "fbcn5UAVanZf6UtG"]

def test_missing_date_raises():
    with pytest.raises(DateNotFoundError):
        most_active_cookies({}, "2020-01-01")

def test_returns_single_most_active_cookie():
    store = {"2018-12-09": ["A", "B", "A", "C"]}
    assert most_active_cookies(store, "2018-12-09") == ["A"]
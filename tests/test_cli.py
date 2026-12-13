from pathlib import Path
import pytest
from cli import main

SAMPLE_LOG = str(Path(__file__).parent.parent / "cookie_log.csv")

def test_prints_most_active_cookie(capsys):
    exit_code = main([SAMPLE_LOG, "-d", "2018-12-09"])
    assert exit_code == 0
    assert capsys.readouterr().out == "AtY0laUfhglK3lC7\n"

def test_missing_file_returns_1(capsys):
    assert main(["nope.csv", "-d", "2018-12-09"]) == 1
    assert "file not found" in capsys.readouterr().err

def test_prints_all_tied_cookies(capsys):
    assert main([SAMPLE_LOG, "-d", "2018-12-08"]) == 0
    assert capsys.readouterr().out == (
        "SAZuXPGUrfbcn5UA\n4sMM2LxV07bPJzwf\nfbcn5UAVanZf6UtG\n"
    )

def test_returns_date_not_in_log(capsys):
    assert main([SAMPLE_LOG, "-d", "2020-01-01"]) == 1
    assert "No cookies logged" in capsys.readouterr().err

def test_exits_invalid_date_with_error():
    with pytest.raises(SystemExit):
        main([SAMPLE_LOG, "-d", "banana"])
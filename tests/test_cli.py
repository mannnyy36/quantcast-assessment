from pathlib import Path
from cli import main

SAMPLE_LOG = str(Path(__file__).parent.parent / "cookie_log.csv")

def test_prints_most_active_cookie(capsys):
    exit_code = main([SAMPLE_LOG, "-d", "2018-12-09"])
    assert exit_code == 0
    assert capsys.readouterr().out == "AtY0laUfhglK3lC7\n"

def test_missing_file_returns_1(capsys):
    assert main(["nope.csv", "-d", "2018-12-09"]) == 1
    assert "file not found" in capsys.readouterr().err
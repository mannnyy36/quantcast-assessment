from log_parser import read_cookie_log, build_date_index
from pathlib import Path

SAMPLE_LOG = Path(__file__).parent.parent / "cookie_log.csv"

def test_reads_rows_and_skips_header():
    rows = read_cookie_log(SAMPLE_LOG)

    assert rows[0] == ["AtY0laUfhglK3lC7", "2018-12-09T14:19:00+00:00"]

def test_stores_csv_in_dictionary():
    cleaned_data = read_cookie_log(SAMPLE_LOG)

    store = build_date_index(cleaned_data)

    assert store["2018-12-09"] == ["AtY0laUfhglK3lC7", "SAZuXPGUrfbcn5UA",
                                "5UAVanZf6UtGyKVS", "AtY0laUfhglK3lC7"]

def test_empty_file_returns_no_rows(tmp_path):
    log = tmp_path / "empty.csv"
    log.write_text("")
    assert read_cookie_log(log) == []
# Most Active Cookie

A command-line program that reads a cookie log and prints the most active cookie(s) for a given day (UTC). If several cookies are tied for the most appearances, all of them are printed, one per line.

## Run

The program uses only the Python standard library and needs Python 3.11 or later.

```bash
./most_active_cookie cookie_log.csv -d 2018-12-09
```

```text
AtY0laUfhglK3lC7
```

A tie prints every winner:

```bash
./most_active_cookie cookie_log.csv -d 2018-12-08
```

```text
SAZuXPGUrfbcn5UA
4sMM2LxV07bPJzwf
fbcn5UAVanZf6UtG
```

If the launcher is not executable on your machine, run `chmod +x most_active_cookie` first.

## Test

Tests use [pytest](https://docs.pytest.org/) and are managed with [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest -v
```

## Design

The code is split into three parts, each with one job:

| File | Responsibility |
| --- | --- |
| `log_parser.py` | Reads the CSV (`read_cookie_log`) and builds an in-memory index of `{date: [cookies]}` (`build_date_index`). |
| `finder.py` | `most_active_cookies(index, day)` counts the cookies for one day and returns all those with the highest count. It never touches files. |
| `cli.py` | Parses arguments with `argparse`, connects the parser and finder, prints results, and returns an exit code. |

`most_active_cookie` is a small launcher that calls `cli.main()`.

Keeping these separate means the finder can be tested with a hand-written dictionary, and the index is built once and can be queried more than once.

## Behaviour

| Situation | Result |
| --- | --- |
| Date has one or more most active cookies | Prints them to stdout, exit code 0 |
| Date is not in the log | Error message on stderr, exit code 1 |
| Log file does not exist | Error message on stderr, exit code 1 |
| `-d` is not a valid `YYYY-MM-DD` date | `argparse` error on stderr, exit code 2 |

Tied cookies are printed in the order they first appear in the log for that date.

## Assumptions

- The file follows the format in the task: a `cookie,timestamp` header, then one `cookie,timestamp` row per line.
- All timestamps are UTC (`+00:00`), as in the sample. The date is taken from the part of the timestamp before the `T`.
- The whole file fits in memory.
- Malformed rows are not handled. A row with fewer than two columns will raise an error.

## Complexity

Reading the log and building the index is O(n) time and memory for n rows. Finding the most active cookies for one day is O(k) for the k rows on that date.

## Possible improvements

- **Time zones:** parse timestamps with `datetime.fromisoformat()` and convert to UTC, so offsets like `+01:00` land on the right day. This would also mean using `date` objects as index keys.
- **Large files:** the log is sorted with the most recent entry first, so the file could be streamed and reading could stop once the dates are older than the one requested.
- **Extensions:** top N cookies, and a range of dates.
- **Malformed input:** skip or report bad rows instead of failing.
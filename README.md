# Quantcast Most Active Cookie

A command-line solution to Quantcast’s Most Active Cookie coding assessment. Given a cookie log and a date, the program reports the cookie or cookies recorded most often on that date.

## Assessment requirements

- Read a CSV cookie log containing a cookie identifier and timestamp.
- Accept the log file path and a date to analyse.
- Count each cookie’s appearances on that date.
- Print every cookie tied for the highest count.
- Ignore records from other dates.

The assessment example uses timestamps in an ISO-like form such as `2018-12-09T14:19:00+00:00` and requests a date with `-d`.

## Requirements

- Python (the project uses `uv` for running commands and tests).
- `uv` installed and available on your `PATH`.

## Run

From the project directory, make the command executable if needed, then run:

```bash
chmod +x most_active_cookie
./most_active_cookie cookie_log.csv -d 2018-12-09
```

The output is the most frequent cookie for the requested date, one cookie per line when there is a tie. For example:

```text
AtY0laUfhglK3lC7
```

Use another input file or date by changing the corresponding arguments:

```bash
./most_active_cookie path/to/cookie_log.csv -d YYYY-MM-DD
```

## Input format

The CSV is expected to have a header and rows with a cookie value followed by a timestamp, for example:

```csv
 cookie,timestamp
AtY0laUfhglK3lC7,2018-12-09T14:19:00+00:00
```

The date is taken from the timestamp’s date portion. Input is expected to follow the assessment’s format; malformed rows and alternate timestamp formats may not be handled.

## How it works

The implementation parses the log and groups cookie records by date using a date-keyed mapping. For the requested day, it counts cookie occurrences, finds the largest count, and returns all cookie values with that count.

For `n` total rows, `k` rows on the requested date, and `u` distinct cookies on that date, the approach takes `O(n + k + u)` time and stores the parsed records in memory (`O(n)` space). This matches the assessment assumption that the input fits in memory.

## Tests

Run the test suite with:

```bash
uv run pytest -v
```

The project’s pytest configuration specifies `tests/` as the test directory. The existing tests were described as covering parsing, ties, and dates with no matching records.

## Project files

The available project context identifies these expected files:

```text
most_active_cookie   Command-line entry point
cookie_log.csv       Example input log
pyproject.toml       Python and pytest configuration
tests/               Automated tests
```

Confirm the filenames against the checked-out project if its layout differs. The README was prepared from the assessment details and implementation summary available in the conversation; the source files and assessment PDF were not present in this workspace when it was written.

## Assumptions

- One cookie value and one timestamp are present on each valid data row.
- The timestamp begins with the date in `YYYY-MM-DD` format.
- All rows are processed in memory.
- All cookies tied for the maximum count are included in the output.

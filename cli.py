from log_parser import read_cookie_log, build_date_index
from finder import most_active_cookies, DateNotFoundError
import argparse
import sys
from datetime import date

def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Find the most active cookie(s) for a given day."
    )
    parser.add_argument("file", help="Path to the cookie log CSV")
    parser.add_argument("-d", "--date", required=True, type=date.fromisoformat,
                        help="Date in YYYY-MM-DD format (UTC)")
    return parser.parse_args(argv)

def main(argv=None):
    args = parse_args(argv)

    try:
        cleaned_data = read_cookie_log(args.file)
    except FileNotFoundError:
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 1

    store = build_date_index(cleaned_data)

    try:
        cookies = most_active_cookies(store, args.date.isoformat())
    except DateNotFoundError as e:
        print(e, file=sys.stderr)
        return 1

    for cookie in cookies:
        print(cookie)

    return 0
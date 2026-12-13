# finder.py
class DateNotFoundError(Exception):
    pass

def most_active_cookies(store, day):
    cookie_counts = {}

    max_count = 0

    active_cookies = []

    if day in store:
        days_cookies = store[day]
    else:
        raise DateNotFoundError(f"No cookies logged on {day}")


    for cookie in days_cookies:
        cookie_counts[cookie] = cookie_counts.get(cookie, 0) + 1
        max_count = max(cookie_counts[cookie], max_count)

    for cookie, count in cookie_counts.items():
        if count == max_count:
            active_cookies.append(cookie)

    return active_cookies
    

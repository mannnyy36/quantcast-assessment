import csv
from collections import defaultdict

def read_cookie_log(csv_file):

    with open(csv_file, "r") as f:
        data = csv.reader(f)

        array_csv = []

        next(data, None)

        for row in data:
            array_csv.append(row)

    return array_csv

def build_date_index(data):

    index = defaultdict(list)

    for row in data:

        cookie, date = row[0], row[1]

        date = date.split('T')[0]

        index[date].append(cookie)
    
    return index

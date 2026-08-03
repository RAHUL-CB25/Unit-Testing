import csv


def calculate_matches_per_year():
    matches_per_year = {}
    with open("./data/mock_matches.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:

            season = row["season"]

            if season in matches_per_year:
                matches_per_year[season] += 1
            else:
                matches_per_year[season] = 1

    return matches_per_year


def execute():

    return calculate_matches_per_year()
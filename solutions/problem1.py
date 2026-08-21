import csv


def calculate_matches_per_year():
    matches_per_year = {}
    with open("./data/mock_matches.csv", "r") as file:
        match_records = csv.DictReader(file)
        for match_record in match_records:
            season = match_record["season"]

            if season in matches_per_year:
                matches_per_year[season] += 1
            else:
                matches_per_year[season] = 1

    return matches_per_year


def execute():

    return calculate_matches_per_year()

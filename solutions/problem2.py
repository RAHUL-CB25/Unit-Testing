import csv


def matches_won_per_year():
    matches_won = {}
    with open("./data/mock_matches.csv", "r") as file:
        match_records = csv.DictReader(file)

        for match_record in match_records:

            season = match_record["season"]
            winner = match_record["winner"]

            if winner == "":
                continue

            if season not in matches_won:
                matches_won[season] = {}

            if winner in matches_won[season]:
                matches_won[season][winner] += 1
            else:
                matches_won[season][winner] = 1

    return matches_won


def execute():

    return matches_won_per_year()
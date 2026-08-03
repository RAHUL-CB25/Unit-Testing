import csv


def extra_runs_conceded(year):

    match_ids = set()

    with open("./data/mock_matches.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["season"] == str(year):
                match_ids.add(row["id"])

    extra_runs = {}

    with open("./data/mock_deliveries.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["match_id"] in match_ids:

                bowling_team = row["bowling_team"]
                runs = int(row["extra_runs"])

                if bowling_team in extra_runs:
                    extra_runs[bowling_team] += runs
                else:
                    extra_runs[bowling_team] = runs

    return extra_runs


def execute():

    return extra_runs_conceded(2016)
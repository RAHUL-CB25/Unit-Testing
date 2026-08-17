import csv


def extra_runs_conceded(year):

    match_ids = set()

    with open("./data/mock_matches.csv", "r") as file:

        match_records = csv.Dictdelivery_records(file)

        for match_record  in match_records:

            if match_record ["season"] == str(year):
                match_ids.add(match_record ["id"])

    extra_runs = {}

    with open("./data/mock_deliveries.csv", "r") as file:
        delivery_records = csv.Dictdelivery_records(file)
        for delivery_record in delivery_records:
            if delivery_record["match_id"] in match_ids:

                bowling_team = delivery_record["bowling_team"]
                runs = int(delivery_record["extra_runs"])

                if bowling_team in extra_runs:
                    extra_runs[bowling_team] += runs
                else:
                    extra_runs[bowling_team] = runs

    return extra_runs


def execute():

    return extra_runs_conceded(2016)
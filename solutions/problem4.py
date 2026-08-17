import csv


def top_economical_bowlers(year):

    match_ids = set()

    with open("./data/mock_matches.csv", "r") as file:
        match_records = csv.DictReader(file)

        for match_record in match_records:

            if match_record["season"] == str(year):
                match_ids.add(match_record["id"])

    bowler_stats = {}

    with open("./data/mock_deliveries.csv", "r") as file:
        delivery_records = csv.DictReader(file)
        for delivery_record in delivery_records:
            if delivery_record["match_id"] in match_ids:
                bowler = delivery_record["bowler"]
                if bowler not in bowler_stats:
                    bowler_stats[bowler] = {
                        "runs": 0,
                        "balls": 0
                    }

                runs = (
                    int(delivery_record["total_runs"])
                    - int(delivery_record["bye_runs"])
                    - int(delivery_record["legbye_runs"])
                )

                bowler_stats[bowler]["runs"] += runs

                if int(delivery_record["wide_runs"]) == 0 and int(delivery_record["noball_runs"]) == 0:
                    bowler_stats[bowler]["balls"] += 1

    economy = {}
    for bowler in bowler_stats:
        balls = bowler_stats[bowler]["balls"]
        if balls > 0:
            overs = balls / 6
            economy[bowler] = round(
                bowler_stats[bowler]["runs"] / overs,
                2
            )

    economy = dict(
        sorted(
            economy.items(),
            key=lambda item: item[1]
        )[:10]
    )
    return economy


def execute():
    return top_economical_bowlers(2015)

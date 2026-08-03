import csv


def top_economical_bowlers(year):

    match_ids = set()

    with open("./data/mock_matches.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:

            if row["season"] == str(year):
                match_ids.add(row["id"])

    bowler_stats = {}

    with open("./data/mock_deliveries.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["match_id"] in match_ids:
                bowler = row["bowler"]
                if bowler not in bowler_stats:
                    bowler_stats[bowler] = {
                        "runs": 0,
                        "balls": 0
                    }

                runs = (
                    int(row["total_runs"])
                    - int(row["bye_runs"])
                    - int(row["legbye_runs"])
                )

                bowler_stats[bowler]["runs"] += runs

                if int(row["wide_runs"]) == 0 and int(row["noball_runs"]) == 0:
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

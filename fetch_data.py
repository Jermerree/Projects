import requests
import json
import os
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "players.json" #file path


def fetch_players():
# STEP 1: Retrieve API key
    api_key = os.getenv("CBBD_API_KEY", "").strip()

    if not api_key:
        raise ValueError("API key is missing")
# STEP 2: Establish API connection
    url = "https://api.collegebasketballdata.com/stats/player/season"

    headers = {
    "Authorization": f"Bearer {api_key}"
}

    params = {
    "season": 2027
}

    response = requests.get(url, headers=headers, params=params, timeout=30)


    response.raise_for_status()

# STEP 3: Convert JSON into Python objects
    data = response.json()


# STEP 4: Identifies unique teams and conferences no repeats if any
    teams = set()
    conferences = set()

    for player in data:
        teams.add(player["team"])
        conferences.add(player["conference"])

    print(conferences)
    print("Total player records:", len(data))
    print("Total teams:", len(teams))

# STEP 5: Transform player statistics
    players = []

    for player in data:
        games = player["games"]

        if games == 0:
            continue
    
    new_player = {
        "name": player["name"],
        "team": player["team"],
        "conference": player["conference"],
        "position": player["position"],
        "ppg": player["points"] / games,
        "rpg": player["rebounds"]["total"] / games,
        "apg": player["assists"] / games,
        "spg": player["steals"] / games,
        "bpg": player["blocks"] / games,
        "tpg": player["turnovers"] / games,
        "mpg": player["minutes"] / games,
        "fg_pct": player["fieldGoals"]["pct"],
        "three_pct": player["threePointFieldGoals"]["pct"],
        "ft_pct": player["freeThrows"]["pct"],
    }

    players.append(new_player)

    if not players:
        raise ValueError("No player data recieved")

    temp_file = DATA_FILE.with_suffix(".tmp")

    with open("players.json", "w") as file:
     json.dump(players,file, indent=4)

    temp_file.replace(DATA_FILE)

    return players
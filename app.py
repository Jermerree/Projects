from flask import Flask, render_template, request
from rankings import ranked_players

app = Flask(__name__)

# Collect available conferences and positions
conferences = set()
positions = set()

for player in ranked_players:
    if player["conference"]:
        conferences.add(player["conference"])

    if player["position"]:
        positions.add(player["position"])

conferences = sorted(conferences)
positions = sorted(positions)

total_players = len(ranked_players)
teams= set()

for player in ranked_players:
    teams.add(player["team"])

total_teams = len(teams)
total_conferences = len(conferences)


@app.route("/")
def home():

    # Retrieve user input
    search = request.args.get("search", "")
    conference = request.args.get("conference", "")
    position = request.args.get("position", "")

    # Pagination settings
    page = request.args.get("page", 1, type=int)
    page = max(1, page)
    per_page = 50

    filtered_players = []

    # Filter players
    for player in ranked_players:

        name_match = search.lower() in player["name"].lower()

        conference_match = (
            conference == "" or player["conference"] == conference
        )

        position_match = (
            position == "" or player["position"] == position
        )

        if name_match and conference_match and position_match:
            filtered_players.append(player)

    # Calculate pagination
    total_pages = max(1, (len(filtered_players) + per_page - 1) // per_page)

    page = min(page, total_pages)

    start = (page - 1) * per_page
    end = start + per_page

    page_players = filtered_players[start:end]

    # Send information to HTML
    return render_template(
        "index.html",
        total_players = total_players,
        total_teams=total_teams,
        total_conferences=total_conferences,
        players=page_players,
        page=page,
        total_pages=total_pages,
        search=search,
        conferences=conferences,
        positions=positions,
        conference=conference,
        position=position
    )
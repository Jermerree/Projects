import csv

data = open("players.csv", "r")
reader = csv.DictReader(data)
players = []


import json

with open("players.json", "r") as file:
  players = json.load(file)



def normalize(stat, average):
   stat_avg = stat / average
   normalized_avg = stat_avg * 100

   if normalized_avg > 100:
      return 100

   return normalized_avg



def reverse_normalize(stat, average):
  
   reversed_stat_avg = stat / average
   times = reversed_stat_avg * 100

   new_time= 100 - times
   if new_time > 0:
    return new_time
   else:
    return 0

def competition_rating(player):
    high_major = ["SEC", "Big Ten", "Big 12", "ACC", "Big East"]

    mid_major = ["A-10", "American", "Mountain West", "WCC", "Pac-12"]

    if player["conference"] in high_major:
        return 1.25

    elif player["conference"] in mid_major:
        return 1.00

    elif player["conference"] is None:
        return 0.65

    else:
        return 0.65
   

def draft_score(player):
   scoring = normalize(player["ppg"],35)
   rebounding = normalize(player["rpg"],15)
   playmaking = normalize(player["apg"],10)
   fg_rating = normalize(player["fg_pct"],57.5)
   three_rating = normalize(player["three_pct"],40)
   ft_rating = normalize(player["ft_pct"],80.0)
   steal_rating = normalize(player["spg"],2.0)
   block_rating = normalize(player["bpg"],1.8)
   turnover_rating = reverse_normalize(player["tpg"],5)
   if player["position"] == "PG":
    overall_score = (scoring * 0.20 ) + (rebounding * 0.05) + (playmaking * 0.25) + (fg_rating * 0.10) + (three_rating * 0.15) + (ft_rating * 0.05) + (steal_rating * 0.10) + (block_rating * 0.05) + (turnover_rating * 0.05)

   elif player["position"] == "SG":
    overall_score = (scoring * 0.30 ) + (rebounding * 0.05) + (playmaking * 0.15) + (fg_rating * 0.10) + (three_rating * 0.15) + (ft_rating * 0.05) + (steal_rating * 0.10) + (block_rating * 0.05) + (turnover_rating * 0.05)

   elif player["position"] == "SF":
    overall_score = (scoring * 0.20 ) + (rebounding * 0.15) + (playmaking * 0.15) + (fg_rating * 0.10) + (three_rating * 0.15) + (ft_rating * 0.05) + (steal_rating * 0.10) + (block_rating * 0.05) + (turnover_rating * 0.05)

   elif player["position"] == "PF":
    overall_score = (scoring * 0.20 ) + (rebounding * 0.25) + (playmaking * 0.05) + (fg_rating * 0.15) + (three_rating * 0.10) + (ft_rating * 0.05) + (steal_rating * 0.05) + (block_rating * 0.10) + (turnover_rating * 0.05)
   elif player["position"] == "C":
     overall_score = (scoring * 0.15 ) + (rebounding * 0.25) + (playmaking * 0.05) + (fg_rating * 0.20) + (three_rating * 0.05) + (ft_rating * 0.05) + (steal_rating * 0.05) + (block_rating * 0.15) + (turnover_rating * 0.05)


   else:
      overall_score = (scoring * 0.25 ) + (rebounding * 0.10) + (playmaking * 0.20) + (fg_rating * 0.15) + (three_rating * 0.10) + (ft_rating * 0.05) + (steal_rating * 0.05) + (block_rating * 0.05) + (turnover_rating * 0.05)
   return overall_score * competition_rating(player)

for player in players:
    player["draft_score"] = draft_score(player)

ranked_players = sorted(
    players,
    key=lambda player: player["draft_score"],
    reverse=True
)
rank = 1

for player in ranked_players:
   player["rank"] = rank
   rank+= 1

counter = 1

for player in ranked_players[:10]:
    print(f"#{counter} {player['name']} - {player['draft_score']:.2f}")
    counter += 1


import pandas as pd
from nhlpy import NHLClient
#dict_keys(['faceoffWinPct', 'gamesPlayed', 'goalsAgainst', 'goalsAgainstPerGame', 'goalsFor', 'goalsForPerGame', 'losses', 'otLosses', 'penaltyKillNetPct', 'penaltyKillPct', 'pointPct', 'points', 'powerPlayNetPct', 'powerPlayPct', 'regulationAndOtWins', 'seasonId', 
#'shotsAgainstPerGame', 'shotsForPerGame', 'teamFullName', 'teamId', 'teamShutouts', 'ties', 'wins', 'winsInRegulation', 'winsInShoot
client = NHLClient()
teamstats = client.stats.team_summary(
    start_season="20152016",
    end_season="20152016"
)

rows = []
for team in teamstats:
    rows.append({

        "Name" : team["teamFullName"],
        "Wins" : team["wins"],
        "Losses" : team["losses"],
        "OTL" : team["otLosses"],
        "Points" : team["points"]

    })

df = pd.DataFrame(rows)
print(df)
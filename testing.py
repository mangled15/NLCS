import requests
import json

base_url = "https://api-dev.guildsaber.com/"

with open("users.json", "r") as f:
    users = json.load(f)
    
NLCS_data = {}
NLCS_data['Players'] = {}
for id in users['users']:
    context_id = 1
    
    player_response = requests.get(f"{base_url}players/{id}")
    cpp_response = requests.get(f"{base_url}contexts/1/members/{id}/context-stats")
    ranked_response = requests.get(f"{base_url}players/{id}/contexts/1/ranked-scores-with-ranked-map?rankedScoreTypes=Accepted&pageSize=2")
    
    player_data = player_response.json()
    cpp_data = cpp_response.json()
    ranked_data = ranked_response.json()
    
    username = player_data['playerInfo']['username']
    total_cpp = round(cpp_data['simplePointsWithRank'][0]['points'], 1)
    highest_pass = ranked_data['data'][0]['rankedMap']['rating']['diffStar']

    try:
        NLCS_data['Players'][f'{username}'] = {
            "cpp": total_cpp,
            "lvl": highest_pass
        }
    except:
        NLCS_data['Players'] = {}
    
with open("NLCS.json", "w") as f:
    json.dump(NLCS_data, f, indent=4)
    
with open("NLCS.json", "r") as f:
    temp = json.load(f)
    
# chat helped me out with this idk lambda at all lol seems pretty useful tho
sorted_players = sorted(
    NLCS_data['Players'].items(),
    key=lambda player: player[1]["cpp"],
    reverse=True
)

for rank, (name, stats) in enumerate(sorted_players, 1):
    print(f"{rank}, {name}: {stats}")
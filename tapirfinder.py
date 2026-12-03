import requests
import json

base_url = "https://api-dev.guildsaber.com/"

allUsers = {}
for i in range(1000):
    try:
        response = requests.get(f"{base_url}players/{i + 1}")
        data = response.json()
            
        name = data['playerInfo']['username']
        print(data['playerInfo']['username'], data['id'])
        
        allUsers[name] = {
            "id": data['id']
        }
        
        if data['playerInfo']['username'].lower() == "tapir":
            print("TAPIR HAS BEEN FOUND")
            break
    except:
        print("ERROR: not found")
        
with open("allCSPlayers.json", "w") as f:
    json.dump(allUsers, f, indent=4)
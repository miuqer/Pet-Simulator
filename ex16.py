import requests
import json
URL="https://api.opendota.com/api/heroes/23/matchups"
print("concting to opendota")
try:
    response=requests.get(URL)
    if response.status_code==200:
        matchup=response.json()
        print(json.dumps(matchup[0],indent=2))
    else:
        print(f"eror: {response.status_code}")
except requests.exceptions.RequestException as e:
    print("no connetion")


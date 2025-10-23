import requests

import json

class ProPlayer:

    def __init__(self,raw_player_data):

        self.name = raw_player_data.get('name', 'N/A') 
        self.team = raw_player_data.get('team_name', 'N/A')
        self.country = raw_player_data.get('country_code', 'N/A')

    def display_info(self):

        print(f"{self.name} plays for {self.team} (Country: {self.country})")

URL="https://api.opendota.com/api/proPlayers"

try:

    data_player=requests.get(URL).json()

    all_pro_players = []

    for player_dict in data_player:

        pro_player=ProPlayer(player_dict)

        all_pro_players.append(pro_player)

    print(f"Total pro players found: {len(all_pro_players)}")

    if all_pro_players: # (مطمئن می‌شیم که حداقل یک بازیکن پیدا شده)

        first_player = all_pro_players[0]

        first_player.display_info()

    else:

        print("No pro players found.")
except requests.exceptions.RequestException as e:

    print(f"error!! {e}")
import requests
import json

class ProPlayer:
    def __init__(self, raw_player_data):
        # استفاده از .get() امن‌تره، چون اگه کلید وجود نداشته باشه کرش نمی‌کنه
        self.name = raw_player_data.get('name', 'N/A') 
        self.team = raw_player_data.get('team_name', 'N/A')
        self.country = raw_player_data.get('country_code', 'N/A')

    def display_info(self):
        print(f"{self.name} plays for {self.team} (Country: {self.country})")

URL = "https://api.opendota.com/api/proPlayers"
all_pro_players = [] # لیست تمیز ما

try:
    data_player = requests.get(URL).json() 

    for player_dict in data_player:
        pro_player = ProPlayer(player_dict)
        all_pro_players.append(pro_player)

    print(f"Total pro players found: {len(all_pro_players)}")

    if all_pro_players:
        first_player = all_pro_players[0]
        first_player.display_info()
    else:
        print("No pro players found.")
    
    # اون خط اشتباه از اینجا حذف شد!

except requests.exceptions.RequestException as e:
    print(f"error!! {e}")
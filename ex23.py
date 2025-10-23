import requests
import json
class Match:
    def __init__(self,raw_data):
        self.match_id=raw_data.get('match_id')
        self.avg_mmr=raw_data.get('avg_mmr',0)
    def display_summary(self):
        print(f"Match ID:{self.match_id}")
class HighBracketMatch(Match):
    def display_summary(self):
        print(f"HIGH BRACKET Match: {self.match_id} (Avg MMR: {self.avg_mmr})")
class LowBracketMatch(Match):
    def display_summary(self):
        print(f"LOW BRACKET Match: {self.match_id} (Avg MMR: {self.avg_mmr})")
class UnknownBracketMatch(Match):
    def display_summary(self):
        print(f"UNKNOWN BRACKET Match: {self.match_id} (Avg MMR: {self.avg_mmr})")
recent_matches=[]
URL="https://api.opendota.com/api/publicMatches"
try:
    raw_match_data=requests.get(URL).json()
    for match_dict in raw_match_data:
        mmr = match_dict.get('avg_mmr', 0)
        if mmr == 0:
                new_match = UnknownBracketMatch(match_dict) 
        elif mmr < 3000:
            new_match = LowBracketMatch(match_dict) 
        else: # 
            new_match = HighBracketMatch(match_dict) 
        recent_matches.append(new_match)
    for game in recent_matches:
        game.display_summary()
except :
    print("eror")

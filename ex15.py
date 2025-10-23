import requests
import json
URL="https://api.opendota.com/api/heroes"
print("concting to opendota")
try:
    response=requests.get(URL)
    if response.status_code==200:
        print("suusece!(code 200) founded!")
        all_herose_data=response.json()
        for hero in all_herose_data:
            if hero['localized_name']=="Kunkka":
                print(json.dumps(hero,indent=2))
                break
    else:
        print(f"eror: {response.status_code}")
except requests.exceptions.RequestException as e:
    print(f"mo connection:{e}")
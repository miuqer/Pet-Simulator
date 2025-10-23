HERO_GUIDE = {
    "1": {
        "Kunkka": ["Carry", "Durable", "Nuker"],
        "Dragon Knight": ["Carry", "Durable", "Pusher"]
    },
    "3": {
        "Axe": ["Initiator", "Durable", "Disabler"],
        "Kunkka": ["Initiator", "Durable", "Nuker"],
        "Dragon Knight": ["Durable", "Pusher", "Disabler"]
    }
}
def suggest_heroes_for_position():
    while True:
        position_choice=input("Position 1 or 3?")
        if position_choice in HERO_GUIDE:
           return HERO_GUIDE[position_choice]
        else:
            print("pls Chose 1 or 3") 
            continue
            
suggested_list=suggest_heroes_for_position()
print(suggested_list)

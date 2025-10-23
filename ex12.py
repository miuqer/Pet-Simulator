pos_3_heroes = {
    "Axe": ["Initiator", "Durable", "Disabler"],
    "Dragon Knight": ["Durable", "Pusher", "Disabler"],
    "Kunkka": ["Initiator", "Durable", "Nuker"]
}

def get_hero_roles(all_heroes_dict, hero_name):
   return all_heroes_dict[hero_name]

# ---------------


axe_roles = get_hero_roles(pos_3_heroes, "Axe")
print(axe_roles)

dk_roles = get_hero_roles(pos_3_heroes, "Dragon Knight")
print(dk_roles)
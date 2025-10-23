import random
def liad_database():
    hero_db={}
    try:
        with open("counters.txt", "r") as file:
            for line in file:
                cleaned_line =line.strip()
                if not cleaned_line:
                    continue
                parts = cleaned_line.split(":")
                if len(parts) == 2:
                    hero_name = parts[0]
                    counters_string = parts[1]
                    counters_list = counters_string.split(',')
                    hero_db[hero_name] = counters_list
                else:
                    print(f"{cleaned_line}")
        return hero_db
    except FileNotFoundError:
        print("file d'snt found")
    return hero_db
COUNTER_PICK_DB=liad_database()   
def get_counters(enmy_hero):
    try:
        return COUNTER_PICK_DB[enmy_hero]
    except KeyError:
        print(f"we have no data for {enmy_hero}.")
        return 
while True:
    Hero_name=input("pls enter the hero's Name: ").lower()
    Counter=get_counters(Hero_name)
    if Counter==None:
        continue
    else:
        print(f"--- The suggested counter is : {random.choice(Counter)}")
        Num=input("for end pls enter end else pls click on enter:\n")
        if Num.lower()=="end":
            break
        else:
            continue

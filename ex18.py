class Hero:
    def __init__(self,hero_name,main_attribute):
        self.hero=hero_name
        self.attribute=main_attribute
    def introduce(self):
        print(f"hi,im {self.hero}")
    def attack(self,enemy_hero):
        print(f"{self.hero} attack to {enemy_hero}!!")
axe=Hero("axe","str")
kunkka=Hero("kunkka","str")
axe.attack("kunkka")
kunkka.attack("axe")

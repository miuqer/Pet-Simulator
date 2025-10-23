class Hero:
    def __init__(self,hero_name,main_attribute):
        self.name=hero_name
        self.attribute=main_attribute
axe=Hero("Axe","str")
kunkka = Hero("Kunkka", "str")
print(axe.name)
print(kunkka.attribute)
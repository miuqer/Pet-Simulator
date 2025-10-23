class Hero:
    def __init__(self,raw_data):
        self.id = raw_data.get('id')
        self.name = raw_data.get('localized_name')
        self.attr = raw_data.get('primary_attr')
    def intdoduce(self):
        print(f"i am {self.name}")
class StrengthHero(Hero):
    def intdoduce(self):
        print(f"im a StrengthHero and my name is {self.name}")
class AgilityHero(Hero):
    def intdoduce(self):
        print(f"im a AgilityHero and my name is {self.name}")
        
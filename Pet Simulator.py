class Pet:
    def __init__(self,name):
        self.name=name
        self._hunger=10
        self._happiness=0
    @property
    def hunger(self):
        return self._hunger
    @property
    def happiness(self):
        return self._happiness
    def feed(self):
        self._hunger-=2
        if self._hunger<0:
            self._hunger=0
    def play(self):
        self._happiness+=2
        if self._happiness>10:
            self._happiness=10
    def pass_time(self):
        if self._hunger<10:
            self._hunger+=1
        if self._happiness>0:
            self._happiness-=1
    def show_status(self):
        print(f"Name: {self.name}, Hunger: {self.hunger}, Happiness: {self.happiness}")
class Dog(Pet):
    def play(self):
        self._happiness+=3
        if self._happiness>10:
            self._happiness=10
        print(f"{self.name} wags its tail!")
class Cat(Pet):
    def play(self):
        self._happiness+=1
        if self._happiness>10:
            self._happiness=10
        print(f"{self.name} purrs")
class Owner :
    def __init__(self,name):
        self._owner_name=name
        self._pets=[]
    def add_pet(self, pet_object):
        self._pets.append(pet_object)
    def feed_all(self):
        for pet in self._pets:
            pet.feed()
    def play_with_all(self):
        for pet in self._pets:
            pet.play()
    def show_all_pets_status(self):
        for pet in self._pets:
            pet.show_status()
mamosh=Dog("mamosh")
barfak=Cat("barfak")
Mehrdad=Owner("Mehrdad")
Mehrdad.add_pet(mamosh)
Mehrdad.add_pet(barfak)
Mehrdad.show_all_pets_status()
Mehrdad.play_with_all()
Mehrdad.show_all_pets_status()
Mehrdad.feed_all()
Mehrdad.show_all_pets_status()

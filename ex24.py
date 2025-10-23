# --- کلاس‌های پایه (ارث‌بری) ---

class Item:
    """کلاس پایه برای تمام آیتم‌های داخل بازی."""
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def __str__(self):
        """متد جادویی برای پرینت کردن شیء"""
        return f"{self.name}: {self.description}"

    def use(self):
        """متد پایه برای استفاده از آیتم (چندریختی)"""
        print(f"You can't really 'use' the {self.name} in any special way.")

class Weapon(Item):
    """یک آیتم خاص که از آیتم ارث‌بری می‌کند."""
    def __init__(self, name, description, damage):
        super().__init__(name, description)
        self.damage = damage

    def use(self):
        """بازنویسی متد use (چندریختی)"""
        print(f"You swing the {self.name}, dealing {self.damage} damage!")

class Key(Item):
    """یک آیتم خاص دیگر که از آیتم ارث‌بری می‌کند."""
    def __init__(self, name, description, unlocks_door):
        super().__init__(name, description)
        self.unlocks_door = unlocks_door

    def use(self):
        """بازنویسی متد use (چندریختی)"""
        print(f"You use the {self.name}. It seems to unlock the '{self.unlocks_door}'.")

# --- کلاس‌های مدیر (ترکیب و کپسوله‌سازی) ---

class Room:
    """یک اتاق در بازی که آیتم‌ها و خروجی‌ها را نگه می‌دارد."""
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self._items = []  # کپسوله‌سازی: آیتم‌های داخل اتاق
        self._exits = {}  # کپسوله‌سازی: {'north': 'Hallway', 'west': 'Kitchen'}

    def add_item(self, item_object):
        """(ترکیب) یک شیء آیتم به اتاق اضافه می‌کند."""
        self._items.append(item_object)

    def add_exit(self, direction, room_name):
        """یک خروجی به اتاق اضافه می‌کند."""
        self._exits[direction] = room_name

    def look(self):
        """توضیحات اتاق، آیتم‌ها و خروجی‌ها را نشان می‌دهد."""
        print(f"\n--- {self.name} ---")
        print(self.description)
        
        if self._items:
            print("\nItems in this room:")
            for item in self._items:
                print(f"- {item.name}")
        
        if self._exits:
            print("\nExits:")
            for direction in self._exits.keys():
                print(f"- {direction}")

    def get_item(self, item_name):
        """آیتم را از اتاق برمی‌دارد (اگر وجود داشته باشد) و آن را حذف می‌کند."""
        for item in self._items:
            if item.name.lower() == item_name.lower():
                self._items.remove(item)
                return item
        return None # آیتم پیدا نشد

class Player:
    """بازیکن را مدیریت می‌کند (ترکیب)"""
    def __init__(self, name):
        self.name = name
        self._inventory = [] # کپسوله‌سازی: آیتم‌هایی که بازیکن حمل می‌کند

    def take_item(self, item_object):
        """(ترکیب) یک شیء آیتم به کوله‌پشتی اضافه می‌کند."""
        self._inventory.append(item_object)
        print(f"You picked up the {item_object.name}.")

    def show_inventory(self):
        """کوله‌پشتی را نشان می‌دهد."""
        if not self._inventory:
            print("Your inventory is empty.")
            return

        print("\nInventory:")
        for item in self._inventory:
            print(f"- {item.name}") # از __str__ استفاده نمی‌کند، فقط اسم

    def use_item(self, item_name):
        """(چندریختی) آیتمی را از کوله‌پشتی پیدا و استفاده می‌کند."""
        found_item = None
        for item in self._inventory:
            if item.name.lower() == item_name.lower():
                found_item = item
                break
        
        if found_item:
            found_item.use() # <-- جادوی چندریختی اینجا اتفاق می‌افتد
        else:
            print(f"You don't have an item called '{item_name}'.")

class Game:
    """کلاس "مغز" که همه‌چیز را مدیریت می‌کند."""
    def __init__(self, player_object):
        self.player = player_object # (ترکیب)
        self._rooms = {}           # (کپسوله‌سازی)
        self._current_room = None  # (کپسوله‌سازی)

    def add_room(self, room_object):
        """یک اتاق به دیکشنری اتاق‌های بازی اضافه می‌کند."""
        self._rooms[room_object.name] = room_object
        # اولین اتاقی که اضافه می‌شود، اتاق شروع است
        if self._current_room is None:
            self._current_room = room_object

    def get_status(self):
        """وضعیت فعلی (اتاق فعلی) را نشان می‌دهد."""
        print(f"\n{self.player.name} is in the {self._current_room.name}.")

    def move(self, direction):
        """بازیکن را به اتاق دیگری منتقل می‌کند."""
        if direction in self._current_room._exits:
            next_room_name = self._current_room._exits[direction]
            self._current_room = self._rooms[next_room_name]
            self.get_status()
            self._current_room.look() # به طور خودکار اتاق جدید را توصیف کن
        else:
            print("You can't go that way.")

    def take(self, item_name):
        """دستور برداشتن آیتم از اتاق."""
        item = self._current_room.get_item(item_name)
        if item:
            self.player.take_item(item)
        else:
            print(f"There is no '{item_name}' here.")
            
    def use(self, item_name):
        """دستور استفاده از آیتم در کوله‌پشتی."""
        self.player.use_item(item_name)

    def look(self):
        """دستور نگاه کردن به اطراف."""
        self._current_room.look()
sword = Weapon(name="Iron Sword", description="A rusty old sword.", damage=10)
key = Key(name="Rusty Key", description="A heavy iron key.", unlocks_door="Treasure Chest")
stone = Item(name="Shiny Stone", description="A simple glowing stone.")
starting_room = Room(name="Dungeon Cell", description="A dark, cold prison cell.")
hallway = Room(name="Stone Hallway", description="A long hallway lit by torches.")
starting_room.add_item(sword)
starting_room.add_item(key)
starting_room.add_item(stone)
starting_room.add_exit("north", "Stone Hallway")
hallway.add_exit("south", "Dungeon Cell")
player1 = Player(name="Arya")
game = Game(player_object=player1)
game.add_room(starting_room)
game.add_room(hallway)
print("--- Game Started. Welcome, Arya! ---")
game.get_status()
game.look()
game.take("Rusty Key")
game.take("Iron Sword")
game.look()
player1.show_inventory()
game.move("north")
game.use("Iron Sword")
game.use("Rusty Key")
game.move("west")
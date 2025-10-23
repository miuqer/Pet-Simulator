class Item:
    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

class VendingMachine:
    def __init__(self):
        self.items = {}
        self._current_balance = 0
        self._total_sales = 0
    
    def add_item(self, code, item_object):
        self.items[code] = item_object

    def insert_money(self, amount):
        if amount > 0:
            self._current_balance += amount
            print(f"Added ${amount}. Current balance: ${self._current_balance}")
        else:
            print("Amount must be positive.")

    def select_item(self, code):
        if code not in self.items:
            print(f"Error: Invalid code '{code}'.")
            return
        
        item = self.items[code]

        if item.quantity <= 0:
            print(f"Sorry, '{item.name}' is out of stock.")
        elif self._current_balance >= item.price:
            item.quantity -= 1
            self._total_sales += item.price
            self._current_balance -= item.price
            print(f"Purchase successful! Enjoy your {item.name}.")
            print(f"Remaining balance: ${self._current_balance}")
        else:
            print(f"Insufficient funds. You need ${item.price} but have ${self._current_balance}.")

    def get_change(self):
        if self._current_balance == 0:
            print("No change to return.")
            return 0
            
        change_amount = self._current_balance
        self._current_balance = 0
        print(f"Returning your change: ${change_amount}.")
        return change_amount


print("--- 1. Initializing Machine ---")
item_coke = Item(name="Coke", price=25, quantity=5)
item_chips = Item(name="Chips", price=15, quantity=10)
item_water = Item(name="Water", price=20, quantity=0)

machine = VendingMachine()

machine.add_item("A1", item_coke)
machine.add_item("A2", item_chips)
machine.add_item("A3", item_water)

print("\n--- 2. Inserting Money ---")
machine.insert_money(50)

print("\n--- 3. Purchase Operations ---")
machine.select_item("A1")
machine.select_item("A1")
machine.select_item("A1")
machine.select_item("A3")
machine.select_item("Z9")

print("\n--- 4. Getting Change ---")
machine.insert_money(10)
machine.get_change()
machine.get_change()

print("\n--- 5. Encapsulation Test ---")
print("Test: 'machine._current_balance' is private by convention.")
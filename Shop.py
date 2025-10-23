class Product:
    def __init__(self,Name,Price):
        self.name=Name
        self.price=Price
    def display_info(self):
        print(f"--{self.name}  price:{self.price}$")
class Book(Product):
    def __init__(self, Author,Name,Price):
        super().__init__(Name,Price)
        self.author=Author
    def display_info(self):
        super().display_info()
        print(f"author : ({self.author})M\n")
class Electronics(Product):
    def __init__(self, Name, Price,Warranty):
        self.warranty=Warranty
        super().__init__(Name, Price)
    def display_info(self):    
        super().display_info()
        print(f"warranty : ({self.warranty})M\n")
class Store:
    def __init__(self):
        self._inventory={} 
        self._sales_log=[]
    def add_product(self, product_object):
        self._inventory[product_object.name]=product_object
    def show_inventory(self):
        for product in self._inventory.values():
            product.display_info()
            print("---------------------")
    def sell_product(self, product_name):
        if product_name in self._inventory:
            del self._inventory [product_name]
            self._sales_log.append(product_name)
            print("succes")
        else: print("not in inventory")
    def show_sales(self):
        print(self._sales_log)
# --- Test Script for Online Store (FIXED) ---

print("--- 1. Setting up the Store and Products ---")

my_store = Store()

# --- FIX: Changed 'name=', 'price=', 'author=', 'warranty=' to uppercase ---
book1 = Book(Name="1984", Price=15, Author="George Orwell")
laptop = Electronics(Name="Super Laptop", Price=1200, Warranty=24)
book2 = Book(Name="Dune", Price=22, Author="Frank Herbert")
# --- End of Fix ---

my_store.add_product(book1)
my_store.add_product(laptop)
my_store.add_product(book2)

print("\n--- 2. Showing Full Inventory ---")
my_store.show_inventory()

print("\n--- 3. Selling Products ---")
my_store.sell_product("Super Laptop")
my_store.sell_product("iPhone 20")
my_store.sell_product("Dune")

print("\n--- 4. Showing Updated Inventory ---")
my_store.show_inventory()

print("\n--- 5. Showing Sales Log ---")
my_store.show_sales()
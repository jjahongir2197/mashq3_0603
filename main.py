class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def sell(self, count):
        if count <= self.quantity:
            self.quantity -= count
            print(f"{count} ta {self.name} sotildi.")
        else:
            print("Yetarli mahsulot yo'q.")

    def restock(self, count):
        self.quantity += count
        print(f"{count} ta mahsulot qo'shildi.")

    def get_info(self):
        return f"{self.name} | {self.price} | {self.quantity}"


class Store:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def show_products(self):
        print("\nMahsulotlar:")
        for p in self.products:
            print(p.get_info())

    def find_product(self, name):
        for p in self.products:
            if p.name == name:
                return p
        return None


def run_store():
    store = Store()

    p1 = Product("Telefon", 2000000, 5)
    p2 = Product("Laptop", 8000000, 3)

    store.add_product(p1)
    store.add_product(p2)

    store.show_products()

    product = store.find_product("Telefon")

    if product:
        product.sell(2)

    store.show_products()


run_store()

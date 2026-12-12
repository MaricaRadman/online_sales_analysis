class Cart:
    
    def __init__(self):
        self.cart_items = []

    # dodavanje proizvoda u korpu
    def add_product(self, product):
        self.cart_items.append(product)

    # metoda vraca ukupnu vrednost korpe
    def total_value(self):
        return sum(product.price for product in self.cart_items)

    # prikazuje proizvode u korpi
    def show_contents(self):
        if not self.cart_items:
            print("Korpa je prazna.")
            return

        for product in self.cart_items:
            print(product)

        print(f"Ukupno za naplatu: {self.total_value():.2f}")
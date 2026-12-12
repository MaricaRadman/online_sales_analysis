class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    # metoda za prikaz informacije o proizvodu        
    def display_info(self):
        print(f"Proizvod: {self.name}, cena: {self.price}, kolicina: {self.quantity}")

    # metoda za azuriranje kolicine proizvoda
    def update_quantity(self, new_quantity):
        self.quantity = new_quantity
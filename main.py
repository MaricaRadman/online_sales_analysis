import random

from product import Product
from product_manager import ProductManager
from cart import Cart

def main():
    product_manager = ProductManager()

    product_manager.dodaj_proizvod("Proizvod 1", 1000)
    product_manager.dodaj_proizvod("Proizvod 2", 2500)
    product_manager.dodaj_proizvod("Proizvod 3", 750)
    product_manager.dodaj_proizvod("Proizvod 4", 300)

    # prikazivanje proiz. i ukupne vrednosti inventara
    product_manager.prikazi_sve_proizvode()
    product_manager.prikazi_ukupnu_vrednost()

    # biranje i dodavanje 3 slucajno odabrana proizvoda
    cart = Cart()
    izabrani_proizvodi = random.sample(product_manager.proizvodi, 3)

    for proizvod in izabrani_proizvodi:
        cart.add_product(Product(proizvod["naziv"], proizvod["cena"], 1))

    print("\nSadrzaj korpe:")
    for proizvod in cart.cart_items:
        proizvod.display_info()

    print(f"Ukupno za naplatu: {cart.total_value():.2f} din.")

if __name__ == "__main__":
    main()

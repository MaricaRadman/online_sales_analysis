# instanciranje klase ProductManager
from product_manager import ProductManager


def main():
    product_manager = ProductManager()

    product_manager.dodaj_proizvod("Majica", 1000)
    product_manager.dodaj_proizvod("Pantalone", 2500)
    product_manager.dodaj_proizvod("Sorc", 750)
    product_manager.dodaj_proizvod("Jakna", 6000)


if __name__ == "__main__":
    main()
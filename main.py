# instanciranje klase ProductManager
from product_manager import ProductManager


def main():
    product_manager = ProductManager()

    product_manager.dodaj_proizvod("Proizvod 1", 1000)
    product_manager.dodaj_proizvod("Proizvod 2", 2500)
    product_manager.dodaj_proizvod("Proizvod 3", 750)

    # prikazivanje proiz. i ukupne vrednosti inventara
    product_manager.prikazi_sve_proizvode()
    product_manager.prikazi_ukupnu_vrednost()

if __name__ == "__main__":
    main()
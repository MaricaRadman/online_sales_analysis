class ProductManager:
    def __init__(self):
        self.proizvodi = []

    # metoda za dodavanje proizvoda
    def dodaj_proizvod(self, naziv, cena):
        if cena < 0:
            raise ValueError("Cena ne moze biti negativna.")

        proizvod = {"naziv": naziv,
                    "cena": cena}
        # dodavanje u listu
        self.proizvodi.append(proizvod)
    
    # metoda za prikaz svih proizvoda
    def prikazi_sve_proizvode(self):
        if not self.proizvodi:
            print("Nema dostupnih proizvoda.")
            return

        for redni_broj, proizvod in enumerate(self.proizvodi, start=1):
            print(f"{redni_broj}. {proizvod['naziv']} — {proizvod['cena']:.2f} din.")

    # prikaz ukupne vrednosti svih proizvoda
    def prikazi_ukupnu_vrednost(self):
        ukupno = sum(proizvod["cena"] for proizvod in self.proizvodi)
        print(f"Ukupna vrednost svih proizvoda: {ukupno:.2f} din.")
        return ukupno
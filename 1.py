import os
os.system("cls")

class Avto:
    def __init__(self, nomi, rangi, narxi, probegi, tezligi):
        self.nomi = nomi
        self.rangi = rangi
        self.narxi = narxi
        self.probegi = probegi
        self.tezligi = tezligi

    def update_probeg(self, yangi_probeg):
        self.probegi = yangi_probeg
        print(f"Probeg yangilandi: {self.probegi} km")

    def update_narx(self, yangi_narx):
        self.narxi = yangi_narx
        print(f"Narx yangilandi: {self.narxi} so'm")

    def info(self):
        print(f"{self.nomi} | {self.rangi} | {self.narxi} so'm | {self.probegi} km | {self.tezligi} km/h")



avto = Avto("Chevrolet Malibu", "Oq", 25000000, 50000, 180)

avto.info()
avto.update_probeg(55000)
avto.update_narx(23000000)
avto.info()
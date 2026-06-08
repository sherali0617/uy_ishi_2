import os
os.system("cls")


class Phone:
    def __init__(self, brand, model, narx, yili):
        self.brand = brand
        self.model = model
        self.narx = narx
        self.yili = yili

    def update_price(self, yangi_narx):
        self.narx = yangi_narx
        print(f"Narx yangilandi: {self.narx} so'm")

    def info(self):
        print(f"{self.brand} {self.model} | {self.yili} yil | {self.narx} so'm")

telefon = Phone("Samsung", "Galaxy S23", 8500000, 2023)

telefon.info()
telefon.update_price(7900000)
telefon.info()
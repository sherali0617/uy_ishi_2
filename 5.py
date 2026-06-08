import os
os.system ("cls")

class Employee:
    def __init__(self, ismi, familiyasi, sana, lavozimi, maoshi):
        self.ismi = ismi
        self.familiyasi = familiyasi
        self.sana = sana
        self.lavozimi = lavozimi
        self.maoshi = maoshi
        self.bonusi = 0

    def set_bonus(self):
        if self.maoshi < 10_000_000:
            self.bonusi = self.maoshi * 0.25
            print(f"{self.ismi} {self.familiyasi} | oylik: {self.maoshi:,} | bonus: {self.bonusi:,.0f} so'm")
        else:
            print(f"{self.ismi} {self.familiyasi} | oylik: {self.maoshi:,} | bonus yo'q")

h1 = Employee("Ali", "Karimov", "2021-03-15", "Dasturchi", 8_000_000)
h2 = Employee("Vali", "Rahimov", "2020-01-10", "Menejer", 12_000_000)
h3 = Employee("Guli", "Saidova", "2022-06-01", "Dizayner", 7_500_000)

for hodim in [h1, h2, h3]:
    hodim.set_bonus()
import os
os.system("cls")

class Restoran:
    def __init__(self, nomi, ish_vaqti):
        self.nomi = nomi
        self.ish_vaqti = ish_vaqti
        self.menyu = []

    def add_food(self, ovqat):
        self.menyu.append(ovqat)
        print(f"'{ovqat}' menyuga qo'shildi")

    def get_work_time(self):
        return f"{self.nomi} ish vaqti: {self.ish_vaqti}"


# Obyekt yaratish
restoran = Restoran("Bahor", "09:00 - 22:00")

restoran.add_food("Osh")
restoran.add_food("Shashlik")
restoran.add_food("Lag'mon")

print(restoran.get_work_time())
print(f"Menyu: {restoran.menyu}")
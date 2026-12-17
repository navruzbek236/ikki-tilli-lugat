
import json
import os


class Lugat:
    def __init__(self):
        self.lugat = {}
        self.fayl = "lugat.json"
        self.yuklash()


    def yuklash(self):
        if os.path.exists(self.fayl):
            with open(self.fayl, "r", encoding="utf-8") as f:
                self.lugat = json.load(f)

    def saqlash(self):
        with open(self.fayl, "w", encoding="utf-8") as f:
            json.dump(self.lugat, f, ensure_ascii=False, indent=4)


    def soz_qoshish(self):
        soz = input("So'zni kiriting: ").lower()
        tarjima = input("Tarjimasini kiriting: ").lower()

        self.lugat[soz] = tarjima
        self.saqlash()

        print("So'z muvaffaqiyatli qo'shildi!")

    def qidirish(self):
        soz = input("Qidiriladigan so'zni kiriting: ").lower()

        if soz in self.lugat:
            print(f"Tarjimasi: {self.lugat[soz]}")
        else:
            print("Bu so'z lug'atda mavjud emas!")

    def korsatish(self):
        if not self.lugat:
            print("Lug'at hozircha bo'sh!")
        else:
            print("\n--- LUG'AT ---")
            for soz, tarjima in self.lugat.items():
                print(f"{soz} - {tarjima}")



lugat = Lugat()

while True:
    print("\n===== IKKI TILLI LUG'AT =====")
    print("1. So'z qo'shish")
    print("2. Tarjimani qidirish")
    print("3. Barcha so'zlarni ko'rish")
    print("4. Chiqish")

    tanlov = input("Tanlovingizni kiriting: ")

    if tanlov == "1":
        lugat.soz_qoshish()

    elif tanlov == "2":
        lugat.qidirish()

    elif tanlov == "3":
        lugat.korsatish()

    elif tanlov == "4":
        print("Dastur tugatildi. Xayr!")
        break

    else:
        print("Noto'g'ri tanlov! Qaytadan urinib ko'ring.")

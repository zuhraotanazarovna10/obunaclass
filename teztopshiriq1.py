#28.01.2026
# #1
# class Transport:
#     def __init__(self, model: str, yil: int) -> None:
#         self.model = model
#         self.yil = yil
#
#     def malumot(self) -> str:
#         return f"Model: {self.model}, Yil: {self.yil}"
#
# class Avtomobil(Transport):
#     def __init__(self, model: str, yil: int,  yonilgi_turi: str) -> None:
#         super().__init__(model, yil)
#         self.yonilgi_turi = yonilgi_turi
#
#     def malumot(self) -> str:
#         baza = super().malumot()
#         return f"{baza}, Yonil'gi: {self.yonilgi_turi} "
#
# class Avtobus(Transport):
#     def __init__(self, model: str, yil: int, orinlar_soni: int) -> None:
#         super().__init__(model, yil)
#         self.orinlar_soni = orinlar_soni
#
#     def malumot(self) -> str:
#         baza = super().malumot()
#         return f"{baza}, O'rinlar: {self.orinlar_soni}"
#
# a = Avtomobil("Cobalt", "2022", "benzin")
# print(a.malumot())
#
# b = Avtobus("Isuzu", "2018", "40")
# print(b.malumot())

# #2
# class Kitob:
#     def __init__(self, nom, muallif, yil):
#         self.nom = nom
#         self.muallif = muallif
#         self.yil = yil
#
#     def taqdimot(self):
#         return f"\"{self.nom}\" - {self.muallif} ({self.yil})"
#
# class Elektronkitob(Kitob):
#     def __init__(self, nom, muallif, yil, fayl_hajmi_mb):
#         super().__init__(nom, muallif, yil)
#         self.fayl_hajmi_mb = fayl_hajmi_mb
#
#     def taqdimot(self):
#         baza = super().taqdimot()
#         return f"{baza}, [Elektron, {self.fayl_hajmi_mb}MB]"
#
# class Audiokitob(Kitob):
#     def __init__(self, nom, muallif, yil, davomiylik_soat):
#         super().__init__(nom, muallif, yil)
#         self.davomiylik_soat = davomiylik_soat
#
#     def taqdimot(self):
#         baza = super().taqdimot()
#         return f"{baza}, [Audio, {self.davomiylik_soat} soat]"
#
# e = Elektronkitob("Python asoslari", "Ali", "2023", "5")
# a = Audiokitob("O'tgan kunlar", "Abdulla Qodiriy", "2020", "12")
#
# print(e.taqdimot())
# print(a.taqdimot())

##09.02.2026
class Obuna:
    def __init__(self, foydalanuvchi, asosiy_narx):
        self.foydalanuvchi = foydalanuvchi
        self.asosiy_narx = asosiy_narx

    def oylik_tolov(self):
        """Oddiy tarif: hech qanday chegirmasiz."""
        return self.asosiy_narx

    def tavsif(self):
        return f"Foydalanuvchi: {self.foydalanuvchi}, Tarif: Oddiy, Oylik to'lov: {self.oylik_tolov()} so'm"


class TalabaObunasi(Obuna):
    def __init__(self, foydalanuvchi, asosiy_narx, talaba_id):
        super().__init__(foydalanuvchi, asosiy_narx)
        self.talaba_id = talaba_id

    def oylik_tolov(self):
        """Talabalar uchun 30% chegirma."""
        baza = super().oylik_tolov()
        chegirma = baza * 0.30
        return int(baza - chegirma)

    def tavsif(self):
        return (
            f"Foydalanuvchi: {self.foydalanuvchi}, "
            f"Tarif: Talaba, Talaba ID: {self.talaba_id}, "
            f"Oylik to'lov: {self.oylik_tolov()} so'm"
        )


class OilaviyObuna(Obuna):
    def __init__(self, foydalanuvchi, asosiy_narx, ekranlar_soni):
        super().__init__(foydalanuvchi, asosiy_narx)
        self.ekranlar_soni = ekranlar_soni

    def oylik_tolov(self):
        """
        1 ta ekran – oddiy narx.
        Har bir qo'shimcha ekran uchun +20% qo'shimcha to'lov.
        """
        baza = super().oylik_tolov()
        if self.ekranlar_soni <= 1:
            return baza
        # (ekranlar_soni - 1) ta qo'shimcha ekran
        koeff = 1 + 0.2 * (self.ekranlar_soni - 1)
        return int(baza * koeff)

    def tavsif(self):
        return (
            f"Foydalanuvchi: {self.foydalanuvchi}, "
            f"Tarif: Oilaviy, Ekranlar: {self.ekranlar_soni}, "
            f"Oylik to'lov: {self.oylik_tolov()} so'm"
        )


def umumiy_oylik(obunalar):
    """Polimorfizm: har bir obuna turining o'z oylik_tolov() metodi chaqiriladi."""
    jami = 0
    for obuna in obunalar:
        jami += obuna.oylik_tolov()
    return jami


if __name__ == "__main__":
    o1 = Obuna("Ali", 100_000)
    o2 = TalabaObunasi("Olim", 100_000, "T-001")
    o3 = OilaviyObuna("Ibrohim", 100_000, 3)

    print(o1.tavsif())
    print(o2.tavsif())
    print(o3.tavsif())

    obunalar = [o1, o2, o3]
    print("Umumiy oylik to'lov:", umumiy_oylik(obunalar))



























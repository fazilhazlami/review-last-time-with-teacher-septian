class Handphone:
    def __init__(self, merk, storage):
        self.merk = merk
        self.storage = storage

    def info(self):
        print("merk:", self.merk)
        print("storage:", self.storage)

hp1 = Handphone("samsung", "128GB")
hp1.info()


class iklan:
    def __init__(self, durasi, tema_iklan):
        self.durasi = durasi
        self.tema_iklan = tema_iklan

    def info(self):
        print("durasi:", self.durasi)
        print("tema_iklan:", self.tema_iklan)

vidhiburan1 = iklan("dua puluh detik", "beng-beng")
vidhiburan1.info()

class Policy:
    def __init__(self, nama, usia, uang_pertanggungan):
        self.nama = nama
        self.usia = usia
        self.uang_pertanggungan = uang_pertanggungan

    def hitung_premi(self):
        premi = 0.02 * self.uang_pertanggungan

        if self.usia > 50:
            premi = premi + (0.30 * premi)

        return premi


class Claim:
    def __init__(self, jumlah):
        self.jumlah = jumlah

    def __add__(self, other):
        return Claim(self.jumlah + other.jumlah)

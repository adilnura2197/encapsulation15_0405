class Uy:
    def __init__(self, manzil, narx):
        self.manzil = manzil
        self.narx = narx

    def narx_oshir(self, qiymat):
        self.narx += qiymat
        print(f"Narx {qiymat} ga oshdi")

    def narx_tushir(self, qiymat):
        self.narx -= qiymat
        print(f"Narx {qiymat} ga tushdi")

    def info(self):
        print(f"Manzil: {self.manzil}")
        print(f"Narx: {self.narx}")


u1 = Uy("Toshkent", 50000)

u1.info()

u1.narx_oshir(10000)
u1.info()

u1.narx_tushir(5000)
u1.info()

class PersegiPanjang:
    # Konstruktor dengan properti panjang dan lebar
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    # Fungsi untuk menghitung keliling
    def keliling(self):
        return 2 * (self.panjang + self.lebar)

    # Fungsi untuk menghitung luas
    def luas(self):
        return self.panjang * self.lebar

    # Fungsi str untuk menampilkan deskripsi objek
    def __str__(self):
        return f"Persegi panjang dengan panjang {self.panjang} cm dan lebar {self.lebar} cm"

try:
    panjang_input = int(input("Masukkan panjang(cm): "))
    lebar_input = int(input("Masukkan lebar(cm): "))
    
    pp = PersegiPanjang(panjang_input, lebar_input)
    print("Keliling:", pp.keliling(), "cm")
    print("Luas:", pp.luas(), "cm²")

except ValueError:
    print("Input harus berupa angka.")
    

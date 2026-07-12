import math


def luas_persegi(sisi):
    return sisi**2


def luas_lingkaran(r):
    return math.pi * r * r


def luas_segitiga(base, height):
    return 0.5 * base * height


def kali_dua(x):
    return x * 2


def lulus(nilai):
    return nilai >= 75


def tampilkan_menu():
    print("\n===Menu===")
    print("1. luas persegi")
    print("2. luas lingkaran")
    print("3. luas segitiga")
    print("4. kali dua")
    print("5. cek kelulusan")
    print("6. keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("pilih menu(1-6):")

        match pilihan:
            case "1":
                sisi = float(input("masukkan sisi persegi:"))
                print(f"luas persegi: {luas_persegi(sisi)}")
            case "2":
                r = float(input("masukkan jari jari lingkaran:"))
                print(f"luas lingkaran: {luas_lingkaran(r)}")
            case "3":
                base = float(input("masukkan alas segitiga:"))
                height = float(input("masukkan tinggi segitiga:"))
                hasil = luas_segitiga(base, height)
                print(f"luas segitiga: {hasil}")
            case "4":
                angka = float(input("masukkan angka:"))
                print(f"hasil kali dua: {kali_dua(angka)}")
            case "5":
                nilai = float(input("masukkan nilai:"))
                if lulus(nilai):
                    print("status:", "Lulus!")
                else:
                    print("status:", "tidak lulus!")
            case "6":
                print("thanks!")
                break
            case _:
                print("pilihan tidak valid!")
if __name__ == "__main__":
   main()

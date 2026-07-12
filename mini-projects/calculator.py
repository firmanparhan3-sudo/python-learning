import math


def luas_persegi(sisi):
    """menghitung luas persegi..."""
    return sisi**2


def luas_lingkaran(r):
    """menghitung luas lingkaran..."""
    return math.pi * r * r


def luas_segitiga(base, height):
    """menghitung luas segitiga..."""
    return 0.5 * base * height


def luas_kubus(sisi):
    """menghitung luas kubus..."""
    return 6 * sisi * sisi


def luas_balok(p, l, t):
    """menghitung luas balok..."""
    return 2 * ((p * l) + (p * t) + (l * t))


# membuat tampilan menu
def tampilkan_menu():
    print("=" * 30)
    print("Kalkulator Penghitung Luas Bangun")
    print("=" * 30)
    print("1. Luas Persegi")
    print("2. Luas Lingkaran")
    print("3. Luas Segitiga")
    print("4. Luas Kubus")
    print("5. Luas Balok")
    print("6. keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("pilih menu:")

        match pilihan:
            case "1":
                sisi = float(input("masukkan sisi persegi:"))
                print(f"Luas persegi: {luas_persegi(sisi)}")
            case "2":
                r = float(input("masukkan jari jari lingkaran:"))
                print(f"luas lingkaran: {luas_lingkaran(r):.2f}")
            case "3":
                base = float(input("masukkan alas segitiga:"))
                height = float(input("masukkan tinggi segitiga:"))
                hasil = luas_segitiga(base, height)
                print(f"luas segitiga: {hasil}")
            case "4":
                sisi = float(input("masukkan sisi kubus:"))
                print(f"Luas kubus: {luas_kubus(sisi)}")
            case "5":
                p = float(input("masukkan tinggi balok:"))
                t = float(input("masukkan panjang balok:"))
                l = float(input("masukkan lebar balok:"))
                hasil = luas_balok(p, t, l)
                print(f"Luas balok: {hasil}")
            case "6":
                print("terimakasih sudah menggunakan layanan kami!")
                break
            case _:
                print("pilihan tidak valid!")
                print("please select 1-6!")


if __name__ == "__main__":
    main()

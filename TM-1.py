# 1. Perkenalan
nama = input("Masukkan Nama: ")
kampus = input("Masukkan Nama Kampus: ")
nim = input("Masukkan NIM: ")

print("\nPerkenalkan Nama saya", nama, ", saya kuliah di", kampus, "dengan NIM", nim)

# 2. Menghitung Luas Segitiga
alas = float(input("\nMasukkan Alas Segitiga: "))
tinggi = float(input("Masukkan Tinggi Segitiga: "))
luas_segitiga = 0.5 * alas * tinggi

print("Luas Segitiga =", luas_segitiga)

# 3. Menghitung Keliling, Luas & Volume Balok
p = float(input("\nMasukkan Panjang Balok: "))
l = float(input("Masukkan Lebar Balok: "))
t = float(input("Masukkan Tinggi Balok: "))

keliling_balok = 4 * (p + l + t)
luas_balok = 2 * (p*l + p*t + l*t)
volume_balok = p * l * t

print("Keliling Balok =", keliling_balok)
print("Luas Balok =", luas_balok)
print("Volume Balok =", volume_balok)

# 4. Menghitung Keliling, Luas & Volume Kubus
s = float(input("\nMasukkan Sisi Kubus: "))

keliling_kubus = 12 * s
luas_kubus = 6 * (s ** 2)
volume_kubus = s ** 3

print("Keliling Kubus =", keliling_kubus)
print("Luas Kubus =", luas_kubus)
print("Volume Kubus =", volume_kubus)
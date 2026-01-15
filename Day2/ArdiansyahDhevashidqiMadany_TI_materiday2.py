# Variabel

# panjang = 5
# lebar = 7
# kata = "Luas"
# nama_bangun = "Persegi Panjang"
# luas = panjang * lebar

# Input Output

# print(f" { kata } { nama_bangun } dengan : \n panjag : { panjang } cm \n lebar : { lebar } cm \n adalah { luas } cm2")
# p = float(input("Masukkan panjang : "))
# l = float(input("Masukkan lebar : "))
# luas = p * l
# print(f"Luas : {luas}")

# Operator Aritmatika

# a = 10
# b = 3
# print("Penjumlahan : ", a + b)
# print("Pengurangan : ", a - b)
# print("Pembagian : ", a / b)
# print("Perkalian : ", a * b)
# print("Modulus : ", a % b)
# print("Pangkat : ", a ** b)

# Operator Logika

# x = True
# y = False
# print("x AND y:", x and y) 
# print("x AND x:", x and x) 
# print("x OR y:", x or y) 
# print("x OR x:", x or x) 

# Operator Perbandingan

# a=4.0
# b=2.5
# c=3.6
# print("c lebih besar dari b:", c > b)
# print("b kurang dari a:", b < a)
# print("b sama dengan c:", b == c)

# Challenge 1

# a=4.0
# b=2.5
# c=3.6
# d=3.6
# print(f"{a} tidak sama dengan {c} = {a != c}")
# print(f"variabel c={c} sama dengan variabel d={d} = {c == d}")
# print(f"{c} lebih kecil sama dengan dari {a} = {c <= a}")
# print(f"{c} lebih besar sama dengan dari {b} = {c >= b}")

# Tuple

# ipk = (3.7, 4.0, 2.9)
# nama = ('budi', 'asep', 'joko')
# print(ipk[1])
# print(f"{nama[0]} memiliki ipk : {ipk[0]}")

# Fungsi

# def persegi_panjang(p, l):
#     keliling = 2 * (p + l)
#     luas = p * l
#     print(f"keliling : {keliling}")
#     print(f"luas : {luas}")
#     return (keliling, luas)

# panjang = int(input("Masukkan Panjang : "))
# lebar = int(input("Masukkan Lebar : "))
# hasil_fungsi = persegi_panjang(panjang, lebar)[1] + 20
# print(f"Hasil fungsi ditambah 20 : {hasil_fungsi}")

# Challange 2

# def hitung_luas(p, l):
#     return p * l

# panjang = int(input('Masukkan panjang lahan (m): '))
# lebar = int(input('Masukkan lebar lahan (m): '))
# print(f"Luas lahan: {hitung_luas(panjang, lebar)} m2")
# harga = int(input('Masukkan lahan harga per m2: '))
# print(f"Total Harga Lahan: {hitung_luas(panjang, lebar) * harga}")

# # Percabangan
# def persegi_panjang(p, l):
#     return p * l

# panjang = int(input('Masukkan panjang lahan (m): '))
# lebar = int(input('Masukkan lebar lahan (m): '))
# luas_lahan = persegi_panjang(panjang, lebar)
# if luas_lahan > 40 :
#     print('Lahan tergolong besar')
# elif luas_lahan == 40:
#     print('Lahan tergolong sedang')
# else :
#     print('Lahan tergolong kecil') 

# Challange 3
# def persegi_panjang(p, l):
#     return p * l

# panjang = int(input('Masukkan panjang: '))
# lebar = int(input('Masukkan lebar: '))
# luas_lahan = persegi_panjang(panjang, lebar)
# print("Luas : ", luas_lahan)
# if luas_lahan >= 40:
#     print("Lahan tergolong besar")
# elif luas_lahan >= 30 and luas_lahan <= 40: # 30 <= luas_lahan <= 40
#     print("Lahan tergolong sedang")
# elif luas_lahan >= 20 and luas_lahan <= 30: # 20 <= luas_lahan <= 30
#     print("Lahan tergolong cukup")
# else:
#     print("Lahan tergolong kecil")

# Perulangan

# for i in range(0, 10):
#     if i == 3:
#         print('ini angka 3')
#     elif i == 7:
#         print('six seven')
#     else:
#         print(i)

# angka = 1
# while angka <= 5:
#     print("Deow Robotic")
#     angka += 1

# Challenge 3
# i = 1
# while i <= 5:
#     print("*" * i)
#     i += 1
    
# i = 5
# while i >= 1:
#     print("*" * i)
#     i -= 1
    

# def persegi_panjang(p,l):
#     kel = 2 * (p+l)
#     L = p * l
#     print(f"Luas : {L}")
#     return kel

# def persegi(s):
#     kel = 4 * s
#     L = s * s
#     print(f"Luas : {L}")
#     return kel

# while True:
#     try:
#         pilihan = int(input('Mau hitung persegi[1] atau persegi panjang[2] : '))
#         if pilihan == 1:
#             sisi = int(input("Masukkan sisi : "))
#             print(f"Keliling : {persegi(sisi)}")
#             if sisi >= 10:
#                 print("persegi luas")
#             elif sisi >= 5:
#                 print("persegi sedang")
#             else:
#                 print("persegi kecil")
#         elif pilihan == 2:
#             panjang = int(input("Masukkan panjang : "))
#             lebar = int(input("Masukkan lebar : "))
#             print(f"Keliling : {persegi_panjang(panjang, lebar)}")
#         else : 
#             print("menu tidak tersedia")
#             break
#     except:
#         print("Tidak valid")





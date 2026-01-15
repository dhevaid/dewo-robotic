phi = 3.14

def kubus():
    s = int(input("Masukkan sisi kubus : "))
    lp = 6 * s * s
    volume = s ** 3
    print(f"Luas Permukaan : {lp}")
    return volume

def balok():
    p = int(input("Masukkan panjang balok : "))
    l = int(input("Masukkan lebar balok : "))
    t = int(input("Masukkan tinggi balok : "))
    lp = 2 * ((p*l) + (p*t) + (l*t))
    volume = p * l * t
    print(f"Luas Permukaan : {lp}")
    return volume

def bola():
    r = int(input("Masukkan jari-jari bola : "))
    lp = 4 * phi * r ** 2
    volume = 4/3 * phi * r ** 3
    print(f"Luas Permukaan : {lp}")
    return volume

def tabung():
    r = int(input("Masukkan jari-jari tabung : "))
    t = int(input("Masukkaan tinggi tabung : "))
    lp = 2 * phi * r * (r + t)
    volume = phi * r ** 2 * t
    print(f"Luas Permukaan : {lp}")
    return volume

def prisma_segitiga():
    panjang_alas = int(input("Masukkan panjang alas prisma : "))
    tinggi_alas = int(input("Masukkan tinggi alas prisma : "))
    tinggi = int(input("Masukkan tinggi prisma : "))
    luas_alas = panjang_alas * tinggi_alas / 2 
    sisi_miring_alas = ((panjang_alas ** 2) + (tinggi_alas ** 2)) ** 0.5
    lp = (2 * luas_alas) + ((sisi_miring_alas * tinggi) * 2) + (panjang_alas * tinggi)
    volume = luas_alas * tinggi
    print(f"Luas Permukaan : {lp}")
    return volume
    
def prisma_segiempat():
    panjang_alas = int(input("Masukkan panjang alas prisma : "))
    lebar_alas = int(input("Masukkan lebar alas prisma : "))
    tinggi = int(input("Masukkan tinggi prisma : "))
    luas_alas = panjang_alas * lebar_alas
    keliling_alas = 2 * (panjang_alas + lebar_alas)
    lp = 2 * luas_alas + keliling_alas * tinggi
    volume = luas_alas * tinggi
    print(f"Luas Permukaan : {lp}")
    return volume

def prisma():
    print("1. Prisma Segitiga \n2. Prisma Segiempat")
    pilihan = int(input("pilih prisma yang mana : "))
    volume = 0
    if pilihan == 1 : 
        volume = prisma_segitiga()
    elif pilihan == 2:
        volume = prisma_segiempat()
    else :
        print("Pilihan tidak valid")
    return volume
    
def limas_segitiga():
    panjang_alas = int(input("Masukkan panjang alas limas : "))
    tinggi_alas = int(input("Masukkan tinggi alas limas : "))
    tinggi = int(input("Masukkan tinggi limas : "))
    luas_alas = panjang_alas * tinggi_alas / 2
    
    luas_sisi_tegak1 = (panjang_alas * tinggi_alas / 2) * 2
    lp = (panjang_alas * tinggi_alas / 2) 
    volume = 1/3 * luas_alas * tinggi
    print(f"Luas Permukaan : {lp}")
    return volume

def limas_segiempat():
    panjang_alas = int(input("Masukkan panjang alas limas : "))
    tinggi_alas = int(input("Masukkan tinggi alas limas : "))
    tinggi = int(input("Masukkan tinggi limas : "))
    luas_alas = panjang_alas * tinggi_alas
    tinggi_sisi_tegak = ((panjang_alas * tinggi_alas) + (tinggi ** 2)) ** 1/2
    luas_sisi_tegak = tinggi_sisi_tegak * panjang_alas
    lp = luas_alas + (luas_sisi_tegak * 4)
    volume = 1/3 * luas_alas * tinggi
    print(f"Luas Permukaan : {lp}")
    return volume

def limas():
    print("1. Limas Segitiga \n2. Limas Segiempat")
    pilihan = int(input("pilih limas yang mana"))
    volume = 0
    if pilihan == 1 : 
        volume = limas_segitiga()
    elif pilihan == 2:
        volume = limas_segiempat()
    else :
        print("Pilihan tidak valid")
    return volume

while True:
    try: 
        print('\n==== Kalkulator Bangun Ruang ====')
        print('1. Kubus \n2. Balok \n3. Bola \n4. Tabung \n5. Prisma \n6. Limas \n0. Keluar')
        pilihan = int(input('Pilih bangun ruang (0 untuk keluar) : '))
        if pilihan == 1:
            print(f'Volume : {kubus()}')
        elif pilihan == 2:
            print(f'Volume : {balok()}')
        elif pilihan == 3:
            print(f'Volume : {bola()}')
        elif pilihan == 4:
            print(f'Volume : {tabung()}')
        elif pilihan == 5:
            print(f'Volume : {prisma()}')
        elif pilihan == 6:
            print(f'Volume : {limas()}')
        elif pilihan == 0:
            print("Terima kasih sudah berkunjung")
            break
    except:
        print('Input tidak valid, harus angka')


    
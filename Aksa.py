#membuat sebuah program menentukan jenis suatu bilangan
total=0
total_bilangan_genap=0
total_bilangan_ganjil=0

while True:
    try:
        angka = int(input("Masukkan bilangan bulat: "))
    except ValueError:
        print("Input harus berupa angka!")
        continue

    #menentukan jenis bilangan positif dan negatif
    if angka > 0:
        print("Bilangan positif")
    elif angka < 0:
        print("Bilangan negatif")

    #menentukan jenis bilangan genap dan ganjil
    if angka % 2 == 0:
        print("Bilangan genap")
        total_bilangan_genap += 1
    else:
        print("Bilangan ganjil")
        total_bilangan_ganjil += 1
    
    total += 1
    
    ulang = input("Ingin input lagi? (y/n): ").lower()
    if ulang  != 'y':
        break
    
print("\n RINGKASAN ")
print("Jumlah bilangan:", total)    
print("Jumlah bilangan genap:", total_bilangan_genap)
print("Jumlah bilangan ganjil:", total_bilangan_ganjil)

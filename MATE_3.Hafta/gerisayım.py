import time

def geri_sayim():
    sayi = int(input("Geri sayım için bir sayı girin: "))
    for i in range(sayi, 0, -1):
        print(i)
        time.sleep(0.5)
    print("Ateşle!\n")

geri_sayim()
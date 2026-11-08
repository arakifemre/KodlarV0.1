import random
def sayi_tutma():
    sayi = random.randint(1,100)
    
    while True:
        tahmin = int(input("1 ile 100 arasında bir sayı tuttum. Tahmin etmeye çalış:"))
        if tahmin< sayi:
                print("Tahmin ettiğin sayıyı arttırman lazım!")
        elif tahmin> sayi:
            print("Tahmin ettiğin sayıyı azaltman lazım!")
        else:
            print("Tebrikler! Doğru tahmin ettin.")
            break
sayi_tutma()
def sayi_Kontrol():
    try:
        sayi = float(input("Lütfen bir sayı giriniz: "))
        print(f"Girdiğiniz sayı: {sayi}")
    except ValueError:
        print("Görünüşe göre bir sayı değil başka bir şey girdiniz. Lütfen bir sayı giriniz. Ondalıklı sayı da girebilirsiniz.")
        sayi_Kontrol()  # Tekrar denemek için fonksiyonu çağırıyoruz
sayi_Kontrol()
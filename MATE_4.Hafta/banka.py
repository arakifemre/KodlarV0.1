
class BankaHesabi:
    def __init__(self, hesap_sahibi, sifre, bakiye: float):
        self.hesap_sahibi = hesap_sahibi
        self.sifre = sifre
        self.bakiye = bakiye
    def yatir(self):
        Ymiktar= float(input("Lütfen hesabınıza yatırmak istediğiniz miktarı giriniz: "))
        if Ymiktar > 0:
            self.bakiye += Ymiktar
            print(f"{Ymiktar} TL hesabınıza yatırıldı. Güncel bakiye: {self.bakiye} TL")
        else:
            print("Para yatırmak için girdiğiniz miktar sıfırdan büyük olmalı..")
        
    def cek(self):
        Cmiktar= float(input("Lütfen hesabınızdan çekmek istediğiniz miktarı giriniz: "))
        if Cmiktar > 0:
            if Cmiktar <= self.bakiye:
                self.bakiye -= Cmiktar
                print(f"{Cmiktar} TL hesabınızdan çekildi. Güncel bakiye: {self.bakiye} TL")
            elif Cmiktar > self.bakiye:
                print("Hesabınızda yeterli bakiye bulunmamaktadır.")
        else:
            print("Çekmek istediğiniz miktarı sıfırdan büyük olacak şekilde girdiğinizden emin olunuz.")


AkifHesap =BankaHesabi("Akif Emre Ar", "123456", 0)


for isimhak in range(5):
    isim = input("Banka hesabınıza giriş yapmak için lütfen isminizi giriniz:")
    if isim == AkifHesap.hesap_sahibi:
        for deneme in range(5):
            sifre = input("Lütfen şifrenizi giriniz:")
            if sifre == AkifHesap.sifre:
                print(f"Hoşgeldiniz {isim}. Hesabınızda {AkifHesap.bakiye} TL bulunmaktadır.")
                while True:
                    islem = input("Lütfen yapmak istediğiniz işlemi seçiniz: (1) Para Yatırma (2) Para Çekme (3)Bakiye Sorgulama (4) Çıkış: ")
                    if islem == "1" or islem == "Para Yatırma":
                         AkifHesap.yatir()
                         print(f"Hesabınızda {AkifHesap.bakiye} TL bulunmaktadır.")
                    elif islem == "2" or islem == "Para Çekme":
                         AkifHesap.cek()
                         print(f"Hesabınızda {AkifHesap.bakiye} TL bulunmaktadır.")
                    elif islem == "3" or islem == "Bakiye Sorgulama":
                        print(f"Hesabınızda {AkifHesap.bakiye} TL bulunmaktadır.")
                    elif islem == "4" or islem == "Çıkış":
                        print("Çıkış yapılıyor...")
                        break
                    else:
                        print("Geçersiz bir işlem seçtiniz. Lütfen örnek olarak verilen formata uygun olacak şekilde tekrar deneyiniz.")
                    
            else:
                deneme = 4 - deneme
                if deneme > 0:
                    print(f"Yanlış şifre girdiniz. Kalan deneme hakkınız: {deneme}. Eğer deneme hakkınızı bitirirseniz sistem kapanacak." 
                  " Şifrenizi unutmanız durumunda bankanız ile iletişime geçmenizi öneririz.")
        else:
            print("Deneme hakkınız bitmiştir. Sistem kapanıyor...")     
        break
    else:
        isimhak = 4 - isimhak
        print(f"Hesap sahibinin ismi ile girdiğiniz isim uyuşmamaktadır. Lütfen tekrar deneyiniz. Kalan deneme hakkınız: {isimhak}." 
               " Eğer deneme hakkınızı bitirirseniz sistem kapanacak.")   
else:
    print("Deneme hakkınız bitmiştir. Sistem kapanıyor...")    

    
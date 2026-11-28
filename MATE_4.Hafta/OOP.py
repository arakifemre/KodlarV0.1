class Araba:
    def __init__(self, marka, model, yil):
        self.marka = marka
        self.model = model
        self.yil = yil
    def bilgi_ver(self):
        return f"Marka: {self.marka}\nModel: {self.model}\nYıl: {self.yil}"
araba1 = Araba("Koenigsegg", "Jesko", 2020)
araba2 = Araba("Porsche", "911", 2021)
soru = "Hangi arabanın bilgilerini görmek istersiniz?(araba1/araba2):"
araba = input(soru)
MetinFormat = f"'{soru[46:59]}'"

if araba == "araba1":
    print(araba1.bilgi_ver())
elif araba == "araba2":
    print(araba2.bilgi_ver())
else:
    print(f"Geçersiz seçim. Lütfen {MetinFormat} formatında olacak şekilde tekrar girin.")
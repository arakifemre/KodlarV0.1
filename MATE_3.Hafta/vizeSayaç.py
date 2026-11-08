from datetime import datetime , timedelta

def vize_sayaci():
    while True:
        tarih = input("Vize tarihini ve saatini giriniz. (YYYY-AA-GG) SS:DK formatında: ")
        
        try:
            vizeTarih = datetime.strptime(tarih, "(%Y-%m-%d) %H:%M")
            simdi = datetime.now()
            sayac = vizeTarih - simdi
            if sayac.total_seconds() <= 0:
                print("Vize tarihi geçmiş. Geç kaldın!")
    
            elif sayac.days >=30:
                print(f"Vizeye daha çok var rahatta kal.")
            else:
                gun = sayac.days
                saat = sayac.seconds // 3600
                dakika = (sayac.seconds % 3600) // 60
                print(f"Vizeye kalan süre: {gun} gün, {saat} saat, {dakika} dakika.")
        except ValueError:
            print("Geçersiz tarih formatı girmişsin. Lütfen '(YYYY-AA-GG) SS:DK' formatına uyacak şekilde tekrar gir.")
vize_sayaci()
toplam = 0

def toplam_hesap():
    toplam = 0
    N = int(input("1'den kaça kadar toplam istiyorsunuz?: "))
    for i in range(N,0,-1):
        toplam += i
    return toplam
print("Toplam: ",toplam_hesap())


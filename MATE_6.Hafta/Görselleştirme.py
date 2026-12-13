import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

gunler = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
sicakliklar = [7, 9, 5, 13, 11, 15, 17]

plt.plot(gunler, sicakliklar, color="red", marker='o')

plt.yticks(sicakliklar)
plt.title("Haftalık Sıcaklık Değişimi")
plt.xlabel("Günler")
plt.ylabel("Sıcaklık (°C)")

plt.show()
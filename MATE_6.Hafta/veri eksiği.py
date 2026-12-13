import pandas as pd
import numpy as np
veri = { 
 "Musteri": ['Ahmet', 'Ayşe', 'Mehmet', 'Fatma', 'Ali'],
 "Yas": [25, np.nan, 30, 22, np.nan],
 "Harcama": [1200, 850, np.nan, 3000, 1500]
}
data = pd.DataFrame(veri)
print(data.isnull().sum())
data.loc[data["Yas"].isnull(),"Yas"] = data["Yas"].mean().round(2)
data.loc[data["Harcama"].isnull(),"Harcama"] = data["Harcama"].median().round(2)
print(f"\nEksik veriler doldurulduktan sonra: \n{data}")

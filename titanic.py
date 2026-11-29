import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('titanic.csv')

df.head()
df.info()
df.describe()
df.isna().sum()

yas = df['Age'].dropna()
ortalama_yas = np.mean(yas)
print(f"Ortalama yaş: {ortalama_yas}")
import numpy as np
import pandas as pd

df=pd.read_csv("titanic.csv")

print("---First Five Records---")
print(df.head())

print("\n---Dataset Information---")
df.info()

print("\n---Summary Statistics---")
print(df.describe(include="all"))

shape_array=np.array(df.shape)
print("\nDataset shape[rows,columns]=",shape_array)
# Cel projektu, to wykazanie, że aktywność fizyczna prowadząca do zmniejszenia procentowej zawartości tłuszczu w organizmie, zwiększa BMD

import pandas as pd
df = pd.read_sas("DXX_H.xpt", format="xport")
df.to_csv('C:\Users\ACER\PycharmProjects\BMDvsActivity\docs/DXX_H.csv')
df.head()
df.columns
df.shape
df.info()
df.describe()
df.isna().sum()
df.duplicated().sum()
df.corr(numeric_only=True)

df.describe(include="all")
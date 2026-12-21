# pip install pyreadstat
# Cel projektu, to wykazanie, że aktywność fizyczna prowadząca do zmniejszenia procentowej zawartości tłuszczu w organizmie, zwiększa BMD
import pyreadstat
import pandas as pd

df,  = pyreadstat.read_xport("PAQ_H.xpt")
print(meta.column_names_to_labels["PAQ_DXDTOBMD"])

df, meta = pyreadstat.read_xport("PAXDAY_H.xpt")


# słownik wszystkich zmiennych jako tabela
labels = pd.DataFrame(meta.column_names_to_labels.items(), columns=["zmienna", "opis"])
# pip install pyreadstat

# Cel projektu, to wykazanie, że aktywność fizyczna prowadząca do zmniejszenia procentowej zawartości tłuszczu w organizmie, zwiększa BMD
import pyreadstat
df, meta = pyreadstat.read_xport("DXX_H.xpt")

print(meta.column_names_to_labels["DXDTOBMD"])  # np. "Total BMD (g/cm^2)"

# słownik wszystkich zmiennych jako tabela
labels = pd.DataFrame(meta.column_names_to_labels.items(), columns=["zmienna", "opis"])
import io, requests, pandas as pd, numpy as np

def get_nhanes(name):
    url = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/{name}.xpt"
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=120)
    r.raise_for_status()
    df = pd.read_sas(io.BytesIO(r.content), format="xport")
    df["SEQN"] = df["SEQN"].astype(int)
    df.to_csv(f"{name}.csv", index=False)
    #nazwy = {
        #"DXDTOBMD": "bmd_cale_cialo",
        #"DXDTOFAT": "masa_tluszczu_g",
        #"DXDTOLE": "masa_beztluszczowa_g",
        #"DXDTOPF": "tluszcz_proc",
        #"DXXNKBMD": "bmd_szyjka_udowa",
        #"PAXMTSD": "mims_dzien",
    #}
    #df = df.rename(columns=nazwy)
    return df

dxx = get_nhanes("DXX_H")


pax = get_nhanes("PAXDAY_H")
paq = get_nhanes("PAQ_H")



# Akcelerometr: średnia dzienna aktywność z ważnych dni
valid = pax[pax["PAXWWMD"] >= 600]
act = (valid.groupby("SEQN")
            .agg(dni=("PAXMTSD", "size"), mims_dzien=("PAXMTSD", "mean"))
            .query("dni >= 4").reset_index())

# Kwestionariusz: MET-minuty na tydzień (konwencja GPAQ: intensywna × 8, reszta × 4)
paq = paq.replace({7: np.nan, 9: np.nan, 77: np.nan, 99: np.nan,
                   7777: np.nan, 9999: np.nan})
def met(yes, days, mins, w):
    return np.where(paq[yes] == 2, 0, paq[days] * paq[mins] * w)

paq["met_tydz"] = (met("PAQ605", "PAQ610", "PAD615", 8) + met("PAQ620", "PAQ625", "PAD630", 4)
                 + met("PAQ635", "PAQ640", "PAD645", 4) + met("PAQ650", "PAQ655", "PAD660", 8)
                 + met("PAQ665", "PAQ670", "PAD675", 4))

df = (dxx.merge(act, on="SEQN", how="left")
         .merge(paq[["SEQN", "met_tydz", "PAD680"]], on="SEQN", how="left"))

import pyreadstat
df, meta = pyreadstat.read_xport("DXX_H.xpt")
opisy = meta.column_names_to_labels   # {"DXDTOBMD": "Total BMD (g/cm^2)", ...}

# nazwa + opis, np. "DXDTOBMD | Total BMD (g/cm^2)"
df_opis = df.rename(columns={k: f"{k} | {v}" for k, v in opisy.items()})

slownik = pd.DataFrame(opisy.items(), columns=["zmienna", "opis"])
slownik.to_csv("slownik_zmiennych.csv", index=False)
# Cel projektu, to wykazanie, że aktywność fizyczna prowadząca do zmniejszenia procentowej zawartości tłuszczu w organizmie, zwiększa BMD

import io, requests, pandas as pd

def get_nhanes(name):
    url = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/{name}.xpt"
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=120)
    r.raise_for_status()
    df = pd.read_sas(io.BytesIO(r.content), format="xport")
    df["SEQN"] = df["SEQN"].astype(int)
    df.to_csv(f"{name}.csv", index=False)
    return df

dxx = get_nhanes("DXX_H")
pax = get_nhanes("PAXDAY_H")
paq = get_nhanes("PAQ_H")
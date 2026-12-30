import pandas as pd

for nazwa in ["DXX_H", "PAQ_H", "PAXDAY_H", "DEMO_H"]:
    df = pd.read_sas(f"{nazwa}.xpt", format="xport", encoding="latin-1")
    df.to_csv(f"{nazwa}.csv", index=False)
    print(f"{nazwa}: gotowe")


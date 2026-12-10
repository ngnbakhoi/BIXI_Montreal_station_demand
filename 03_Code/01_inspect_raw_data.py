import pandas as pd

path = "/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/01_Raw_Data/DonneesOuvertes2025_010203040506070809101112.csv"

ends = pd.read_csv(path, usecols=["ENDSTATIONNAME", "ENDTIMEMS"])
print(ends.isna().sum())
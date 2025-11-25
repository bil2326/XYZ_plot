import pandas as pd
from src.config import XYZ_FILE, CHUNK_SIZE

def load_xyz(full_load=False):
    usecols = [0, 1, 2]  # X, Y, Z

    if full_load:
        return pd.read_csv(
            XYZ_FILE,
            sep=r'\s+',       # <-- ajouter r pour raw string
            header=None,
            usecols=usecols,
            names=['X','Y','Z']
        )

    return pd.read_csv(
        XYZ_FILE,
        sep=r'\s+',           # <-- raw string ici aussi
        header=None,
        usecols=usecols,
        names=['X','Y','Z'],
        chunksize=CHUNK_SIZE
    )

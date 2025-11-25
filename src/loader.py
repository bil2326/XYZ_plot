# src/loader.py
import pandas as pd

def load_xyz(file_path, chunk_size=500_000, full_load=False):
    
    usecols = [0, 1, 2]  # X, Y, Z

    if full_load:
        return pd.read_csv(
            file_path,
            sep=r'\s+',
            header=None,
            usecols=usecols,
            names=['X','Y','Z']
        )

    return pd.read_csv(
        file_path,
        sep=r'\s+',
        header=None,
        usecols=usecols,
        names=['X','Y','Z'],
        chunksize=chunk_size
    )

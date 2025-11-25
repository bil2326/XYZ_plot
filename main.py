# main.py
from src.loader import load_xyz
from src.processor import sample_points, filter_by_z
from src.plotter import plot_xz
from src.config import CHUNK_SIZE, DATA_DIR

import pandas as pd
import os

def main():
    print("=== XYZ Plotter Multi-Files ===")

    # Liste automatiquement tous les fichiers XYZ dans le dossier DATA_DIR
    xyz_files = [os.path.join(DATA_DIR, f) for f in os.listdir(DATA_DIR) if f.lower().endswith('.xyz')]
    if not xyz_files:
        print(f"No .xyz files found in {DATA_DIR} folder!")
        return

    print(f"Found {len(xyz_files)} XYZ file(s) in {DATA_DIR}:")
    for f in xyz_files:
        print("  -", f)

    dfs = []
    labels = []

    for i, file_path in enumerate(xyz_files):
        chunks = load_xyz(file_path, chunk_size=CHUNK_SIZE)
        df = pd.concat([sample_points(chunk) for chunk in chunks])
        df = filter_by_z(df)
        dfs.append(df)
        labels.append(os.path.basename(file_path))
        print(f"{len(df)} points loaded and sampled from {file_path}")

    # Tracer toutes les courbes sur un seul graphique
    plot_xz(dfs, labels=labels)

if __name__ == "__main__":
    main()

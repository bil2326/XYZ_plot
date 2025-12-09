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
        
        # Liste pour stocker les chunks sous-échantillonnés
        dfs_chunks = []
        total_points = 0

        for chunk in chunks:
            total_points += len(chunk)
            sampled_chunk = sample_points(chunk)
            dfs_chunks.append(sampled_chunk)

        df = pd.concat(dfs_chunks)
        df = filter_by_z(df)

        dfs.append(df)
        labels.append(os.path.basename(file_path))

        print(f"Sampled {len(df)} points out of {total_points} from {file_path}")

    # Tracer toutes les courbes sur un seul graphique
    plot_xz(dfs, labels=labels)


if __name__ == "__main__":
    main()

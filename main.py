from src.loader import load_xyz
from src.processor import sample_points, filter_by_z
from src.plotter import plot_xz, plot_3d
import pandas as pd

def main():
    print("=== XYZ Plotter ===")

    # Charger les données
    print("Chargement du fichier XYZ...")
    chunks = load_xyz(full_load=False)

    # Fusionner + échantillonnage
    df = pd.concat([sample_points(chunk) for chunk in chunks])
    print(f"{len(df)} points chargés après échantillonnage.")

    # Filtrage éventuel
    df = filter_by_z(df, zmin=None, zmax=None)

    
    plot_xz(df)
  
if __name__ == "__main__":
    main()

# src/plotter.py
import matplotlib.pyplot as plt

def plot_xz(dfs, labels=None):
 
    plt.figure(figsize=(10,6))

    for i, df in enumerate(dfs):
        df_sorted = df.sort_values('X')
        label = labels[i] if labels else None
        plt.plot(df_sorted['X'], df_sorted['Z'], marker='o', linestyle='-', markersize=2, label=label)

    plt.xlabel('X')
    plt.ylabel('Z')
    plt.title('Comparative Z vs X for multiple XYZ files')
    plt.grid(True)
    if labels:
        plt.legend()
    plt.show()

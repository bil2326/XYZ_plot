import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def plot_xz(df):
    
    df_sorted = df.sort_values('X')

    plt.scatter(df['X'], df['Z'], s=1)
    plt.xlabel('X')
    plt.ylabel('Z')
    plt.title('Z en fonction de X')
    plt.show()

def plot_3d(df):
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(df['X'], df['Y'], df['Z'], s=1)
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    plt.title('Nuage de points 3D')
    plt.show()

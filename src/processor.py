from src.config import SAMPLE_FRACTION 

def sample_points(df):
    if SAMPLE_FRACTION > 0:
        return df.sample(frac=SAMPLE_FRACTION)
    return df

def filter_by_z(df, zmin=None, zmax=None):
    if zmin is not None:
        df = df[df['Z'] >= zmin]
    if zmax is not None:
        df = df[df['Z'] <= zmax]
    return df


import pandas as pd

def load_data(path="data/sample_dataset.csv"):
    df = pd.read_csv(path)
    return df

import os
import pandas as pd

def ensure_dir(file_path):
    """Ensure directory of a file path exists."""
    directory = os.path.dirname(file_path)
    if directory and not os.path.exists(directory):
        os.makedirs(directory)

def load_data(file_path):
    """Load csv data."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File {file_path} tidak ditemukan.")
    return pd.read_csv(file_path)

def save_data(df, file_path):
    """Save data to csv and ensure parent folders exist."""
    ensure_dir(file_path)
    df.to_csv(file_path, index=False)
    print(f"Data disimpan ke {file_path}")

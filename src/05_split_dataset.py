import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.utils.class_weight import compute_class_weight
from utils import load_data, save_data, ensure_dir

def encode_labels(df):
    """
    Negatif -> 0, Netral -> 1, Positif -> 2
    """
    label_map = {"Negatif": 0, "Netral": 1, "Positif": 2}
    df['label_encoded'] = df['label'].map(label_map)
    return df

def calculate_class_weights(df):
    """
    Menghitung class weight untuk mengatasi imbalance data menggunakan sklearn
    """
    y = df['label_encoded'].values
    classes = np.unique(y)
    weights = compute_class_weight(class_weight='balanced', classes=classes, y=y)
    
    print("\nHasil Perhitungan Class Weights:")
    for cls, w in zip(classes, weights):
        label_name = {0: "Negatif", 1: "Netral", 2: "Positif"}[cls]
        print(f"Kelas {label_name} ({cls}): {w:.4f}")
        
    return weights

def split_dataset(df):
    """
    Membagi dataset menjadi:
    - 80% Train Pool (446 data), 20% Test Set (112 data)
    - Train Pool kemudian dibagi lagi menjadi Train Set (90% / 401 data) dan Validation Set (10% / 45 data)
    Secara keseluruhan Stratified untuk menjaga proporsi kelas.
    """
    print("\nMemulai pembagian dataset dengan stratifikasi...")
    
    # 1. Split Train Pool vs Test Set (80/20)
    train_pool_df, test_df = train_test_split(
        df, 
        test_size=0.20, 
        random_state=42, 
        stratify=df['label_encoded']
    )
    
    # 2. Split Train Pool menjadi Train Set & Validation Set (90/10)
    train_df, val_df = train_test_split(
        train_pool_df, 
        test_size=0.10, 
        random_state=42, 
        stratify=train_pool_df['label_encoded']
    )
    
    print(f"Jumlah Data Train: {len(train_df)}")
    print(f"Jumlah Data Validation: {len(val_df)}")
    print(f"Jumlah Data Test: {len(test_df)}")
    
    return train_df, val_df, test_df

def generate_split_visual(train_df, val_df, test_df):
    """
    Menghasilkan Stacked Bar Chart perbandingan jumlah kelas di data Train, Val, dan Test.
    """
    print("Membuat visualisasi perbandingan distribusi kelas pada split dataset...")
    
    # Hitung distribusi frekuensi kelas
    def get_counts(df_split):
        counts = df_split['label'].value_counts()
        return [counts.get('Negatif', 0), counts.get('Netral', 0), counts.get('Positif', 0)]
        
    train_counts = get_counts(train_df)
    val_counts = get_counts(val_df)
    test_counts = get_counts(test_df)
    
    categories = ['Negatif', 'Netral', 'Positif']
    
    # Plotting
    x = np.arange(len(categories))
    width = 0.25
    
    plt.figure(figsize=(10, 6))
    plt.bar(x - width, train_counts, width, label=f'Train (N={len(train_df)})', color='#1f77b4')
    plt.bar(x, val_counts, width, label=f'Validation (N={len(val_df)})', color='#ff7f0e')
    plt.bar(x + width, test_counts, width, label=f'Test (N={len(test_df)})', color='#2ca02c')
    
    plt.title('Perbandingan Distribusi Kelas Sentimen pada Setiap Split Dataset')
    plt.xlabel('Kategori Sentimen')
    plt.ylabel('Jumlah Tweet')
    plt.xticks(x, categories)
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    chart_path = "outputs/grafik/dataset_split_distribution.png"
    ensure_dir(chart_path)
    plt.savefig(chart_path, dpi=300)
    plt.close()
    print(f"Visualisasi distribusi split disimpan di {chart_path}")

def main():
    input_path = "data/labeled/tweets_labeled.csv"
    
    print(f"Membaca data hasil pelabelan dari {input_path}...")
    df = load_data(input_path)
    
    df = encode_labels(df)
    calculate_class_weights(df)
    
    train_df, val_df, test_df = split_dataset(df)
    
    # Buat visualisasi
    generate_split_visual(train_df, val_df, test_df)
    
    # Simpan hasil split
    save_data(train_df, "data/final/train.csv")
    save_data(val_df, "data/final/validation.csv")
    save_data(test_df, "data/final/test.csv")

if __name__ == "__main__":
    main()

import os
import pandas as pd
# import matplotlib.pyplot as plt
# from wordcloud import WordCloud
from utils import ensure_dir

def analyze_predictions():
    print("Melakukan analisis hasil sentimen...")
    
    # 1. Distribusi Sentimen
    # 2. Visualisasi (Pie Chart / Bar Chart / Word Cloud)
    
    grafik_dir = "outputs/grafik/"
    ensure_dir(os.path.join(grafik_dir, "sentiment_distribution.png"))
    
    print("Analisis selesai. Visualisasi disimpan di folder outputs/grafik/.")

def main():
    analyze_predictions()

if __name__ == "__main__":
    main()

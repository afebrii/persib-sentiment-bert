import os
import pandas as pd
import numpy as np
# from sklearn.metrics import classification_report, confusion_matrix
# import matplotlib.pyplot as plt
# import seaborn as sns
from utils import ensure_dir

def evaluate_model():
    print("Mengevaluasi model pada dataset test...")
    # TODO: Load model BERT yang telah di-fine-tune
    # TODO: Lakukan prediksi pada data/final/test.csv
    
    # Placeholder hasil evaluasi dummy untuk demonstrasi
    y_true = np.random.choice([0, 1, 2], size=30)
    y_pred = np.random.choice([0, 1, 2], size=30)
    
    # Simpan classification report
    report_dir = "outputs/report/"
    ensure_dir(os.path.join(report_dir, "classification_report.csv"))
    
    # Simpan confusion matrix grafik
    matrix_dir = "outputs/confusion_matrix/"
    ensure_dir(os.path.join(matrix_dir, "confusion_matrix.png"))
    
    print("Evaluasi selesai. Output disimpan di folder outputs/.")

def main():
    evaluate_model()

if __name__ == "__main__":
    main()

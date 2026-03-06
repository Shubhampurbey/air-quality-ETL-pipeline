import pandas as pd

def extract_data():

    file_path = r"C:\Users\spurb\OneDrive\Desktop\air_quality_pipeline\data\air_quality.csv"

    data = pd.read_csv(file_path)

    print("Dataset Loaded Successfully")

    return data
from scripts.extract import extract_data
from scripts.transform import transform_data
from scripts.load import load_data

def run_pipeline():

    print("Starting ETL Pipeline")

    data = extract_data()

    data = transform_data(data)

    load_data(data)

    print("Pipeline Completed")

if __name__ == "__main__":
    run_pipeline()
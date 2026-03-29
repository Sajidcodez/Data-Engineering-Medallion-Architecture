import pandas as pd

def extract_data(file_path):
    """
    Reads the raw CSV file into a pandas DataFrame.
    """
    data_frame = pd.read_csv(file_path)
    return data_frame

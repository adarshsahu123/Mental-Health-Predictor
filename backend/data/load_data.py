# This file is to load the dataset from the csv file

import os
import pandas as pd

def load_data():
    # Get the absolute path of the current file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, "Student Mental health.csv")
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Dataset not found at: {file_path}")
    
    df = pd.read_csv(file_path)
    return df
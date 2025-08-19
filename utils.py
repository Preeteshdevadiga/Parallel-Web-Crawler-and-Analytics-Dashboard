import pandas as pd
import os

def save_results(results, filename='data/results.csv'):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    df = pd.DataFrame(results)
    df.to_csv(filename, index=False)

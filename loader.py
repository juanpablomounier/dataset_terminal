"""
LOAD.PY

If it's possible, loads the csv file and save it into a returnable variable called csv.
"""

import pandas as pd

def load(file):
    try:
        csv = pd.read_csv(file)
        print("CSV successfully loeaded.\n\n")
    except:
        raise ValueError("File couldn't be loaded. Please verify file's name and path.\n")
    return csv
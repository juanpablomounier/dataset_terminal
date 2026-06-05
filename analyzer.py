"""
ANALYZER.PY

Analyzes a few elements of the dataframe and save them into returnable variables for showing purposes.
"""

import pandas as pd

def analyze(df):
    df_shape = df.shape
    df_columns = df.columns
    df_datatypes = df.dtypes
    df_nulls = df.isnull().sum()
    df_summary = df.describe()

    return df_shape, df_columns, df_datatypes, df_nulls, df_summary


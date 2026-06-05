"""
MAIN.PY

Orchestrates the pipeline. It call all the methods in order to load, analyze and show data.
"""

import pandas as pd
from loader import load
from analyzer import analyze
from visualizer import visualize

print("*"*27)
print("WELCOME TO DATASET_TERMINAL")
print("*"*27)
print("\n")


file = "datasets/ev_market_2026.csv"
df = load(file)
shape, columns, datatypes, nulls, summary = analyze(df)
visualize(shape, columns, datatypes, nulls, summary)

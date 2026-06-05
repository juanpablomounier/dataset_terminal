"""
VISUALIZER.PY

Shows the analysis in the terminal.
"""

def visualize(shape, columns, dtypes, nulls, summary):
    print(f"The dataframe's shape is: \n Rows: {shape[0]}\n Columns: {shape[1]}\n")
    print("-"*25)
    print("\n")
    print(f"Columns: \n")
    for column in columns:
        print(column)
    print("\n")
    print("-"*25)
    print("\n")
    print(f"The data types for each column are:\n\n{dtypes}")
    print("\n")
    print("-"*25)
    print("\n")
    print(f"The amount of missing values per column are:\n\n {nulls}")
    print("\n")
    print("-"*25)
    print("\n")
    print(f"A quick summary of the data: \n{summary}\n")



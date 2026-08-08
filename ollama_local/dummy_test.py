from constants import CSV_FILE_NAME
import pandas as pd

df:pd.DataFrame = pd.read_csv(CSV_FILE_NAME)
print(df.columns)
if not tuple({'Title', 'Review', 'Rating', 'Date'}) in tuple({df.columns.tolist()}):
    print('Not Found')
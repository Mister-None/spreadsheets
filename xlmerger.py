import pandas as pd
import glob
import os

folder_path = ''  

all_files = glob.glob(os.path.join(folder_path, "*.xlsx"))

list_of_dataframes = []

for file in all_files:
    try:
        df = pd.read_excel(file)
        list_of_dataframes.append(df)
    except Exception as e: pass

merged_df = pd.concat(list_of_dataframes, ignore_index=True)

output_file = 'Merged_Data.xlsx'

merged_df.to_excel(output_file, index=False) 

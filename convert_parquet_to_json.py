import pyarrow.parquet as pq
import os, sys
import pandas as pd

src_folder = "yellow_trip/"
files = os.listdir(src_folder)
print(files)


for file in files:
    if(file.endswith("parquet")):
        table = pq.read_table(src_folder + file)
        dataframe = table.to_pandas()
        file_name = file.split(".")[0]
        dataframe.to_json(path_or_buf="yellow_trip_json/" + file_name  + ".json",orient="records",lines=True)



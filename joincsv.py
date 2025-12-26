import pandas as pd
import glob
import os
from datetime import datetime

#read files
path_dir = "."
files = glob.glob(path_dir +"/*.csv")
lists = []

for file in files:
    filename = os.path.splitext(os.path.basename(file))[0]
    #print(filename)
    df = pd.read_csv(file)
    
    lists.append(df)

#横axis = 1,縦axis = 0
timestamp = datetime.now().strftime("%Y%m%d")
output_filename = f"output_{timestamp}.csv"
df = pd.concat(lists,axis=0)
df.to_csv(output_filename,index=False,encoding='utf-8')

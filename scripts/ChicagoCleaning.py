'''
This script imports and cleans the Chicago dataset in order to match the OpenRefine-cleaned Met and Artists datasets.
'''

import pandas as pd
import numpy as np
from hashing import compute_file_hash, check_hash

Chicago = pd.read_json("Data/imports/AIofChicago.jsonl", lines = True) 
Chicago["cleanAY"] = pd.to_numeric(Chicago["main_reference_number"].str.split(".", expand = True)[0], errors = "coerce")
Chicago["cleanAY"] = np.where(Chicago["cleanAY"] < 1870, None, Chicago["cleanAY"])
Chicago = Chicago.astype({"cleanAY": "float64"})

Chicago.to_csv('Data/Cleaned-Chicago.csv', index=False)

EH_Cleaned_Chicago = "60cacd889253cd6058e29b19b75ab05cabc3e7e574a954a8d7e961813a3a01a6"
check_hash("Data/Cleaned-Chicago.csv", EH_Cleaned_Chicago, "results/chicagohash.txt")


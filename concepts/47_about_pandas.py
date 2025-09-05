"""
Pandas Library
- Pandas library for tabular data processing like xlsx, csv, database etc
- In Pandas library, we have many classes and functions
    -- Few class names are : DataFrame, Series etc
    -- Few function names are: read_csv(), read_excel() etc
- Main class is DataFrame class
- In DataFrame class, we have methods related to tabular data
"""
print("Inside pandas library")
print("-"*20)
# ---------------

import pandas as pd
print(dir(pd))

print("#"*40, end="\n\n")
#################################

print("Inside DataFrame class")
print("-"*20)
# ---------------

import pandas as pd
print(dir(pd.DataFrame))

print("#"*40, end="\n\n")
#################################

print("DataFrame Example - 1")
print("Store the values in a DataFrame")
print("-"*20)
# ---------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30, 40, 50], [60, 70, 80, 90, 100], [110, 120, 130, 140, 150]])
print(my_df)

print("#"*40, end="\n\n")
#################################

print("DataFrame Example - 2")
print("Store the values in a DataFrame")
print("-"*20)
# ---------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30, 40, 50], [60, 70, 80, 90, 100], [110, 120, 130, 140, 150]],
                     index=["r1", "r2", "r3"],
                     columns=["c1", "c2", "c3", "c4", "c5"]
                     )
print(my_df)

print("#"*40, end="\n\n")
#################################

print("DataFrame Example - 3")
print("Access each value using index")
print("-"*20)
# ---------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30, 40, 50], [60, 70, 80, 90, 100], [110, 120, 130, 140, 150]])
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[rows_index , columns index]
print("One Cell:", my_df.iloc[0,0], sep="\n", end="\n\n")

print("One row:", my_df.iloc[0], sep="\n", end="\n\n")

print("One Column:", my_df.iloc[:,0], sep="\n", end="\n\n")

print("Few Rows:", my_df.iloc[0:2], sep="\n", end="\n\n")

print("Few Columns:", my_df.iloc[: , 1:5:2], sep="\n", end="\n\n") # 1,3,

print("Few Rows and Few Columns:", my_df.iloc[1:3 , 2:4 ], sep="\n", end="\n\n")

print("#"*40, end="\n\n")
#################################

# ---------------
# How to activate virtual environment in command prompt
# ---------------
# C:\python_training\concepts>cd ..
#
# C:\python_training>cd myvenv1
#
# C:\python_training\myvenv1>cd Scripts
#
# C:\python_training\myvenv1\Scripts>activate
#
# (myvenv1) C:\python_training\myvenv1\Scripts>
#
# (myvenv1) C:\python_training\myvenv1\Scripts>deactivate
#
# C:\python_training\myvenv1\Scripts>
#################################
"""
Seaborn: Plotting graphs
https://pypi.org/project/seaborn/

matplotlib:
https://pypi.org/project/matplotlib/
"""

print("Get Expense Data From my_expenses.xlsx")
print("-"*20)
# ---------------

import pandas as pd
my_expenses_data_df = pd.read_excel("my_expenses.xlsx")
print(my_expenses_data_df)

print("#"*40, end="\n\n")
#################################



print("Graph-1: plotting lineplot")
print("-"*20)
# ---------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.lineplot(my_expenses_data_df)

plt.show()

print("#"*40, end="\n\n")
#################################

print("Graph-2: plotting lineplot")
print("-"*20)
# ---------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.lineplot(data=my_expenses_data_df, x="Month", y="Amount Spent")

plt.show()

print("#"*40, end="\n\n")
#################################

print("Graph-4: plotting barplot")
print("-"*20)
# ---------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.barplot(data=my_expenses_data_df, x="Month", y="Amount Spent")

plt.show()

print("#"*40, end="\n\n")
#################################

print("Graph-5: plotting barplot: Save the graph")
print("-"*20)
# ---------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.barplot(data=my_expenses_data_df, x="Month", y="Amount Spent")

plt.savefig("my_expenses.png")

print("Graph saved in my_expenses.png")

print("#"*40, end="\n\n")
#################################
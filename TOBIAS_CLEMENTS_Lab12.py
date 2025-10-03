import pandas as pd

revenue = pd.Series([1000,900,1100,400,2000],['Mon','Tue','Wed','Thu','Fri'], name='revenue')
expenses = pd.Series([900,900,900,900,900],['Mon','Tue','Wed','Thu','Fri'])

print("Wednsday Revenue:\n",revenue.iloc[2])
print("Tuesday-Thursay Expenses:\n",expenses.iloc[1:4])

Average = revenue - expenses
print("Net Profit:")
print(Average)









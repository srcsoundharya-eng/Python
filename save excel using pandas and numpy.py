import numpy as r
import pandas as pd
y = r.array([3, 4, 5, 6])
df = pd.DataFrame(y, columns=['Numbers'])
df.to_excel('data1d.xlsx', index=False)
print("Data is successfully saved in Excel format!")

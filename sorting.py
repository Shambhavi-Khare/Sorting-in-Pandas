#sorting data
#SORTING DATA IN COLUMN sort_values()
#df.sort_values(by="Column Name",True/False, inplace=True)

import pandas as pd

data={
    "Name":["Arun","Varun","Karan"],
    "Age":[28,34,22],
    "Salary":[25000,30000,50000]
}

df=pd.DataFrame(data)
df.sort_values(by="Age",ascending=False,inplace=True)
print(df)
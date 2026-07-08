import pandas as gt
data={"Name":["Ravi","Anu","Hari","Devi"],"Marks":[80,None,75,None]}
pf=gt.DataFrame(data)
print(pf)
null=pf.isna()
count_null=pf.isna().sum()
print(null)
print(count_null)

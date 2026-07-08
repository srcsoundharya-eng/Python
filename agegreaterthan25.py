import pandas as gt
data={"Name":["Ravi","Anu","Hari","Devi"],"Marks":[80,None,75,None]}
pf=gt.DataFrame(data)
print(pf)
c=pf.dropna(axis=1,inplace=False)
print(c)

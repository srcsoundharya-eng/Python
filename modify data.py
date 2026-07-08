import pandas as gt
data={"Name":["Ravi","Anu","Hari"],"Marks":[65,70,80]}
pf=gt.DataFrame(data)
print(pf)
pf["Grade"]=["C","B","A"]
print(pf)


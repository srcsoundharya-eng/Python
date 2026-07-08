import pandas as gt
data={"Name":["A","B","C","D"],"Age":[25,30,22,35],"Salary":[30000,50000,25000,70000]}
pf=gt.DataFrame(data)
print(pf)
sal_greater=pf[pf["Salary"]>30000]
print(sal_greater)

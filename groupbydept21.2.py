import pandas as s
data={"Department":["HR","HR","IT","IT","Sales"],"Employee":["Ravi","Anu","Hari","Kiran","Devi"],"Salary":[30000,35000,50000,55000,40000]}
d=s.DataFrame(data)
print(d)
v=d.groupby('Department')['Salary'].mean()
print(v)


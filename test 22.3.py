import pandas as y
data={"Name":["Ravi","Anu","Hari","Devi","Kiran"],"Department":["IT","HR","IT","Sales","HR"],"Age":[25,28,30,24,27],"Salary":[40000,35000,50000,32000,38000]}
d=y.DataFrame(data)
print(d)
d["Bonus"]=d["Salary"]*0.1
print(d)
d["Credited Salary"]=d["Salary"]+d["Bonus"]
print(d)

import pandas as f
import matplotlib.pyplot as t
data={"student name":["anu","venu","thara","revathy","simran"],"student marks":[44,66,77,75,48]}
p=f.DataFrame(data)
print(p)
p.plot(kind='bar',x="student name",y="student marks")
t.title("student assessment")
t.xlabel("student name")
t.ylabel("student marks")
t.show()

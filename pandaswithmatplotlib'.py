import pandas as f
import matplotlib.pyplot as t
data={"student name":["anu","venu","thara","revathy","simran"],"student marks":[44,66,77,75,48]}
p=f.DataFrame(data)
print(p)
p["student marks"].plot(kind='hist')
t.show()

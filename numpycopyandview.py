import numpy as r
t=r.array([23,33,44,56,32])
y=t.copy()
i=t.view()
y+=3
i+=2
print(y)
print(i)
print(t)

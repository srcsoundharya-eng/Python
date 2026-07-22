import numpy as i
t=i.array([23,33,24,55,97])
h=t.copy()
g=t.view()
print(h+2)
g+=5
print(g)
print(t)

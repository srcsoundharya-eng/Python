import numpy as j
u=j.array(["grade","toddler","fear"])
t=u.copy()
k=u.view()
t[1]="machine"
print(t)
k[0]="brand"
print(k)
print(u)

import numpy as r
y=r.array([3,4,5,6])
r.save('data1d.',y)
print("Data is saved")
o=r.load('data1d.npy')
print("loaded data",o)

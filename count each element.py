s=[12,13,23,45,23,12,66,23,44,33,13]
d={}
for i in s:
    if i in d:
        d[i]+=1
        print(d)
    else:
        print("this element appears at one time",d)

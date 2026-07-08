def r(n):
    sq=[]
    for i in n:
        v=i**2
        sq.append(v)
    return sq
n=[]
k=int(input("no of entries"))
for i in range (k):
    s=int(input("enter the value"))
    n.append(s)
    print(n)
print(n)
r(n)
print(r(n))
    

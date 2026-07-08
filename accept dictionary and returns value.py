s={}
v=0
k=int(input("enter the no of entries"))
for i in range (k):
    m=input("enter the key")
    n=int(input("enter the value"))
    s[m]=n
    if s[m]>v:
        v=s[m]
print("Maximum value", v)
print(s)
   
        

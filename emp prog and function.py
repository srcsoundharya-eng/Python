r=int(input("enter the no of entries"))
w=[]
y=[]
l=set()
m={}
for i in range (r):
   s=input("enter the emp name:")
   w.append(s)
   f=int(input("enter the employee ID"))
   y.append(f)
   dt=input("enter the department")
   l.add(dt)
   sal=int(input("enter the salary"))
   m[s]=sal
print(w)
print(tuple(y))
print(l)
print(m)
print("name",w[i],"emp id",y[i],"department",l[i],"salary",sal[i])
C:\Users\ad\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Python\Python 3.14

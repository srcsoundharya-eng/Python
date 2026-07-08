def h(a):
    n=[]
    for i in a:
        if (i%2==0):
            n.append(i)
            print("even number",i)
        else:
            print("ODD number",i)
    return n
            
list=[2,5,6,8,56,98]
even=h(list)
print("even list", even)

     

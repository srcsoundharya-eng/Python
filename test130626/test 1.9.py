a=int(input("enter employee salary:"))
if(a>=50000):
    n=(a+(a*0.10))
    print("salary credited including bonus=",n)
elif(a>=30000):
    n=(a+(a*0.05))
    print("salary credited including bonus=",n)
else:
    print("Salary credited without bonus",a)
    
        

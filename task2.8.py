m=int(input("enter the units consumed:"))
if (m>0 and m<101):
    n=0
    print("Its free if consumed range is within 100 units=",n)
elif(m>100 and m<501):
    n=5
    print("cost per consumed unit=",n)
elif(m>500 and m<1001):
    n=7.25
    print("cost per consumed unit=",n)
else:
    print("please reachout to electric board")

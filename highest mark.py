marks = {"Arun": 85,"Divya": 92,"Kiran": 78,"Meena": 95}
high=0
for i in marks:
       if marks[i] > high:
        high=marks[i] 
print("Highest marks",high)
print("highest scoring student",i,"=",high)

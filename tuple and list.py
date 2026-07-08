--#Tuple is immutable we cannot change or replace its value.
--#list is mutable we can change or replace its value. also tuple can be converted to list to update the changes and then it can be revert back#--
#for example#
l=[1,2,3]
l[1]=88
print(l)
s=(23,45,34)
s[0]=22
print(s)
this will get item assignment error
so we can convert this tuple to list and update the changes to store in tuple
h=(12,23,24,54,66)
g=list(h)
g[2]=34
print(g)
print(tuple(g))

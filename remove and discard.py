s={2,3,4,5,3,}
s.remove(5)
print(s)
s.discard(4)
print(s)
s.discard(6)
print(s)
s.remove(6)
print(s)
--#remove() is used to remove particular element in 
Both remove and delete will deletes the element. In remove if I try to delete item not exist it throws error.
In discard If i try to item not exist it does not throws error just gives result of existing values



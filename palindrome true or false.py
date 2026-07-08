def is_palindrome(r):
    v=r[::-1]
    if r==v:
        print("Palidrome")
        return True
    else:
        print("Not palindrome")
        return False
print(is_palindrome("gape"))

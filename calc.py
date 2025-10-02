def do(a,b,o):
    if o=="add":
        return a+b
    if o=="sub":
        return a-b
    if o=="mult":
        return a*b
    if o=="div":
        if b==0:
            print("error: division by zero") 
        else:
            return a/b
print("CALCULATOR") 
x=input("1st number")
y=input("2nd number")
z=input("Operation")
print("Answer is:", do(int(x),int(y),z))
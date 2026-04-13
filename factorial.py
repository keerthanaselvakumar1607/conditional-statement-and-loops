num=(int(input("enter a number")))
fact=1
if num<0:
    print("the factorial is not possible for negative numbers")
else:
    for in range(1,num+1):
        fact=fact*i
    print("the factorial is equal to ",fact)
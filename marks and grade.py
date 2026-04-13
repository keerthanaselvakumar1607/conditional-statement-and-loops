t=int(input("enter tamil mark"))
e=int(input("enter english mark"))
m=int(input("enter maths mark"))
s=int(input("enter sience mark"))
ss=int(input("enter social mark"))
tot=eval("t+e+m+s+ss")
per=tot/5
print("the total is",tot)
print("the percentage is",per)
if per>=90:
    print("the grade is o")
elif per>80 and per<89:
    print("the grade is A+")
elif per>70 and per<79:
    print("the grade is A")
elif per>60 and per<69:
    print("the grade is B+")
elif per>50 and per<59:
    print("the grade is b")
elif per>50 and per<54:
    print("the grade is c")
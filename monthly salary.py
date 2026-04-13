s=float(input("enter your monthly salary"))
d=int(input("enter the number of days as you absent"))
if d<=2:
   print("the final salary is=",s)
elif d>2:
   fs=s-(d-2)*500
   print("the final salary after deduction is=",fs)
else:
   print("invalid")

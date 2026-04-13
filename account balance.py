a=float(input("enter your intial account balance"))
print("1.deposit")
print("2.withdrawl")
choice=int(input("enter your choice"))
t=float(input("enter your transaction amount"))
if choice==1:
   print("\nTYPE OF TRANSACTION IS DEPOSIT\n")
   if t<500:
      print("the amount should be greater than 500")
   else:
      print("the balance is=",a+t)
      print("..your amount transaction is completed successfully..")
elif choice==2:
   print("\nTYPE OF TRANSACTION IS WITHDRAWAL\n")
   wa=a-t
   if wa<1000:
      print("the minimum balance should be greater than 1000 to withdraw")
   else:
      print("the balance is=",wa)
      print("..the amount withdrawal is completed successfully..")
else:
   print("invalid")


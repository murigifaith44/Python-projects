#age=int(input("Enter age\n"))
#if age>=35:
 #   print("You are a youth")

#elif age > 18:
 #   print("You are the legal age")
#elif age<0:
 #   print("You are not born yet")
#else:
 #    print("You are not the legal age")

response=input("What would like to order today?\n")

if response == 'latte':
    print("Order has been placed")
elif response=='espresso':
   print("Unavailable for order")
else:
    print("Order cannot be placed")


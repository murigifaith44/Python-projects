item= input("What would you to purchase today?\n")
price= float(input("How much for each?\n")) 
quantity= float(input("How many would you like?\n"))

total= quantity * price
#print(total)

print(f"You have purchased {quantity} " + item + f",which costs{price}\n." + f"You are to pay ksh {total} ")
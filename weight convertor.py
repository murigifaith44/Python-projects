weight=float(input("Enter your weight in kilograms\n"))
unit= input("Weight converted into?\n")
if unit=='mg':
    weight= weight*100000
    print(weight)
elif unit=='g':
    print(weight*1000)
elif unit== 'l':
    weight=weight *2.205
    print(weight)
else:
    print(f"the {unit} is invalid")


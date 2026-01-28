operator=input("Enter an operator\n")
num1= int(input("Enter the first number\n"))
num2= int(input("Enter the second number\n"))
if operator=='+':
    print(num1+num2)
elif operator== '-':
    print(num1-num2)
elif operator== '/':
    print(num1/num2)
elif operator== '*':
    print(num1*num2)
else:
    print("Your operator is invalid")



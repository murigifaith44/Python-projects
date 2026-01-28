#validate user input
#username must not contain spaces
# username must not contain  digits
#username is not more than 12 characters

name=input("Enter your name\n") 
name.find(" ")# find method to find spaces
name.isalpha()#checks if the username contains of only alphabets


if len(name)>12:
    print("Invalid")
elif not name.find(" ")== -1:
    print("Username can't contain spaces")
elif not name.isalpha():
    print("Your username can't contain numbers")
else:
    print("Valid")
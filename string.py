 ## a string is a series of chars
name = input("Enter your full name :")
phone_number = input("Enter your Phone number :")

##result = name.find("o")##first occuurance
##result = name.rfind("Q")
##result = name.upper()
result = name.isdigit()
result = name.isalpha()
result = phone_number.count("-")
phone_number = phone_number.replace("-" , "")
print(result)
print(help(str))
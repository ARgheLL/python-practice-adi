print("----------------------the calculator--------------------")
operator=input("enter the operator : + - * /")
num1=float(input("enter the first number"))
num2=float(input("enter the second number"))
if operator== "=":
    print(num1+num2)
elif operator=="-":
    print(num1-num2)
elif operator == "*":
    print(num1*num2)
else:
    print(round(num1/num2,2))
print("----------------------the end of calculator--------------------")
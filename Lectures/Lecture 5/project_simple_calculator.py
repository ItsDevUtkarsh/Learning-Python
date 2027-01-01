operator = input("Enter An Operstor U Want To Use ( + , - , * , /) : ")

num1 = int(input("Enter Your First Number : "))
num2 = int(input("Enter Your Second Number : "))

if operator == "+":
	result = num1 + num2
	print(f"The Result {num1} {operator} {num2} Is = {result}")
elif operator == "-":
	result = num1 - num2
	print(f"The Result {num1} {operator} {num2} Is = {result}")
elif operator == "*":
	result = num1 * num2
	print(f"The Result {num1} {operator} {num2} Is = {result}")
elif operator == "/":
	result = num1 / num2
	print(f"The Result {num1} {operator} {num2} Is = {result}")
else:
	print(f"The {operator} Is Not A Valid Operator") 


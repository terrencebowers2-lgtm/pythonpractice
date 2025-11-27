num1 = float(input("Enter first number: "))
op = (input("Enter operator: "))
num1 = float(input("Enter second number: "))

num1 = 5
num2 = 10 

if op == "+":
    print(num1 + num2)
elif op == "-":
    print(num1 - num2)
elif op == "/":
    print(num1 / num2)
elif op == "*":
    print(num1 * num2)
else:
    print("Invalid operator")
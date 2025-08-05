#Ask the user  for input
num1= float(input("Enter first number: "))
num2= float(input("Enter second number: "))
#ask user for operation
operation = input("Enter operation (+, -, *, /): ")
#Perform the operation
if operation == '+':
    result = num1 + num2
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = num1 * num2
elif operation == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error!  Invalid operation!."`
        # display user the result
print(f"{num1} {operation} {num2} = {result}")

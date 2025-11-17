num1 = float(input("Enter your first number:"))
num2 = float(input("Enter your second number:"))
operator = str(input("Choose your operator(+, -, *, /)"))

result = 0

if operator == "+":
        result = num1 + num2

elif operator == "-":
        result = num1 - num2 
elif operator == "*":
        result = num1 * num2
elif operator == "/":
        result = num1 / num2 
        if num2 == "0": 
            print("invalid, cant divide by zero")
        else:
            result = num1 / num2
print("Invalid operator sign!")    
print(result)    
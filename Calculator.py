#Calculadora 

Number1 = int(input("Write the first number:"))
Number2 = int(input("Write the second number:"))
Operation = input ("Choose the operation you want to calculate: +, -, *, /: ")

if Operation == "+":
    result = Number1 + Number2
    print("The result is:", result)

elif operation == "-":
    result = Number1 - Number2
    print("The result is:", result)

elif Operation == "*":
    result = Number1 * Number2
    print("The result is:", result)

elif Operation == "/":
    if Number2 != 0:
        result = Number1 / Number2
        print("The result is:", result)
    else:
        print("Error: Division by zero is not allowed.")

print("End of the algorithm")

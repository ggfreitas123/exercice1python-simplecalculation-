import math


operation = input("enter operation (Simple Operation, Advanced Operation): ")

if operation == "Simple Operation" or operation == "Simple":
    operation = input("What simple operation would you like to do (+, -, *, /) ? ")
    n1 = float(input("enter first number : "))
    n2 = float(input("enter second number : "))
    match operation:
        case "+":
            print(n1 + n2)
        case "-":
            print(n1 - n2)
        case "*":
            print(n1 * n2)
        case "/":
            print(n1 / n2)
        case _:
            print("Invalid Operation")
elif operation == "Advanced Operation" or operation == "Advanced":
    operation = input("What advanced operation would you like to do (Power, Sqrt, Round_UP, Round_DOWN, Round) ? ")
    if operation == "Pow" or "Power":
        n1 = float(input("enter the base number : "))
        n2 = float(input("enter the exponent : "))
        print(math.pow(n1, n2))
    elif operation == "Sqr" or "Sqrt":
        n1 = float(input("enter the number : "))
        print(math.sqrt(n1))
    elif operation == "Round" or "Round":
        n1 = float(input("enter the number : "))
        print(math.round(n1,2))
    elif operation == "Round_UP" or "Round_UP":
        n1 = float(input("enter the number : "))
        print(math.ceil(n1))
    elif operation == "Round_DOWN" or "Round_DOWN":
        n1 = float(input("enter the number : "))
        print(math.floor(n1))
    else:
        print("Invalid Operation")

else :
    print("Invalid Operation")
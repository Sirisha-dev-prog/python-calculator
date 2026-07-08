import math

print("CONSOLE CALCULATOR")
print("1.Addition(+)")
print("2.Subtraction(-)")
print("3.Multiplication(*)")
print("4.Division(/)")
print("5.Remainder(%)")
print("6.To The Power Of(**)")
print("7.Division Results In Whole Number(//)")
print("8.Factorial(!)")
print("9.Square Root(sqrt)")
print("10.Cube Root(cbrt)")


while True: #calculator keepings running till the user chooses to stop

    option = int(input("Enter Your Option: "))

    if option == 9:
        num = float(input("Enter Number: "))
        result = num ** (1/2)
    elif option == 10:
        num = float(input("Enter Number: "))
        result = num ** (1/3)
    elif option == 8:
        num = int(input("Enter Number: "))
        if num >= 0 :
            factorial = 1
            while num > 0:
                factorial = factorial * (num)
                num -= 1
            result = factorial
        else:
            result="Factorial is not defined for negative numbers"
    else:
        if option == 1:
            num1 = float(input("Enter Number: "))
            num2 = float(input("Enter Second Number: "))
            result = num1 + num2
        elif option == 2:
            num1 = float(input("Enter Number: "))
            num2 = float(input("Enter Second Number: "))
            result = num1 - num2
        elif option == 3:
            num1 = float(input("Enter Number: "))
            num2 = float(input("Enter Second Number: "))
            result = num1 * num2
        elif option == 4:
            num1 = float(input("Enter Number: "))
            num2 = float(input("Enter Second Number: "))
            if num2 != 0:
                result = num1 / num2
            else: 
                result = "Error! Division by Zero."
        elif option == 5:
            num1 = float(input("Enter Number: "))
            num2 = float(input("Enter Second Number: "))
            if num2 != 0:
                result = num1 % num2
            else: 
                result = "Error! Division by Zero."
        elif option == 6:
            num1 = float(input("Enter Number: "))
            num2 = float(input("Enter Second Number: "))
            result = num1 ** num2
        elif option == 7:
            num1 = float(input("Enter Number: "))
            num2 = float(input("Enter Second Number: "))
            if num2 != 0:
                result = num1 // num2
            else: 
                result = "Error! Division by Zero."

    print("Result : ",result)

    choice = input("Do another calculation? (YES/NO) : ").upper()
    if choice != "YES":
        print("Calculator Closed.")
        break








    
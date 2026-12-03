a = float(input("Enter a number: "))
b= float(input("Enter another number: "))
operator = input("Enter an operator (+, -, *, /): ")
match operator:
    case "+":
        result = a + b
        print("addition =", a+b)
    case "-":
        result = a - b
        print("subtraction =", a-b)
    case "*":
        result = a * b
        print("multiplication =", a*b)
    case "/":
        if b != 0:
            result = a / b
            print("division =", a/b)
        else:
            print("cannot divide by zero.")
    case _:
        print("Invalid operator. ")
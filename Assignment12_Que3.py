def Operations(a,b):
    Sum = a+b
    Result = print("Addition is :",Sum)
    Subtract = a-b
    Result = print("Subtraction is :",Subtract)
    Multiply = a*b
    Result = print("Multiplication is :",Multiply)
    Div = a/b
    Result = print("Division is :",Div)

def main():
    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))

    Operations(No1,No2)

if __name__ == "__main__":
    main()
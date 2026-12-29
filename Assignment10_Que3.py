def Factorial(a):
    Fact = 1
    for i in range(1,a+1):
        Fact = Fact * i

    print("Factorial = ",Fact)

def main():
    No = int(input("Enter a number :"))

    Factorial(No)

if __name__ == "__main__":
    main()
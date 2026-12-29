def Sum(a):
    Ans = 0
    while a>0:
        Digit = a%10
        Ans = Ans + Digit
        a = a//10
    print("Sum = ",Ans)

def main():
    No = int(input("Enter a number :"))

    Sum(No)

if __name__ == "__main__":
    main()
def Sum(a):
    Ans = 0
    for i in range(1,a+1):
        Ans = Ans + i

    print("Sum = ",Ans)

def main():
    No = int(input("Enter a number :"))

    Sum(No)

if __name__ == "__main__":
    main()
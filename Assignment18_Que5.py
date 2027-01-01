import MarvellousNum

def ListPrime(Arr):
    Sum = 0

    for i in Arr:
        if MarvellousNum.ChkPrime(i):
            Sum = Sum + i

    return Sum

def main():
    Arr = []

    No = int(input("Enter number of elements: "))

    print("Enter elements:")
    for i in range(No):
        Value = int(input())
        Arr.append(Value)

    Result = ListPrime(Arr)

    print("Addition of prime numbers:", Result)

if __name__ == "__main__":
    main()
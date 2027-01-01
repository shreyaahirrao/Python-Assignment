def Maximum(Arr):
    Max = Arr[0]

    for i in Arr:
        if i > Max:
            Max = i

    return Max

def main():
    Arr = []

    No = int(input("Enter number of elements: "))

    print("Enter elements:")
    for i in range(No):
        Value = int(input())
        Arr.append(Value)

    Result = Maximum(Arr)

    print("Maximum number:", Result)

if __name__ == "__main__":
    main()
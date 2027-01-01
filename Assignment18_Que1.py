def AddList(Arr):
    Sum = 0

    for i in Arr:
        Sum = Sum + i

    return Sum

def main():
    Arr = []

    No = int(input("Enter number of elements: "))

    print("Enter elements:")
    for i in range(No):
        Value = int(input())
        Arr.append(Value)

    Result = AddList(Arr)

    print("Addition:", Result)

if __name__ == "__main__":
    main()
def Minimum(Arr):
    Min = Arr[0]

    for i in Arr:
        if i < Min:
            Min = i

    return Min

def main():
    Arr = []

    No = int(input("Enter number of elements: "))

    print("Enter elements:")
    for i in range(No):
        Value = int(input())
        Arr.append(Value)

    Result = Minimum(Arr)

    print("Minimum number:", Result)

if __name__ == "__main__":
    main()
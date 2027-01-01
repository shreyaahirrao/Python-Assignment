def Frequency(Arr, No):
    Count = 0

    for i in Arr:
        if i == No:
            Count = Count + 1

    return Count

def main():
    Arr = []

    No = int(input("Enter number of elements: "))

    print("Enter elements:")
    for i in range(No):
        Value = int(input())
        Arr.append(Value)

    Search = int(input("Enter element to search: "))

    Result = Frequency(Arr, Search)

    print("Frequency:", Result)

if __name__ == "__main__":
    main()
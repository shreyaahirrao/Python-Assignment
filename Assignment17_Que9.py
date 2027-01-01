def CountDigit(No):
    Count = 0

    while No > 0:
        No = No // 10
        Count = Count + 1

    return Count

def main():
    No = int(input("Enter a number: "))
    Result = CountDigit(abs(No))

    print("Number of digits:", Result)

if __name__ == "__main__":
    main()
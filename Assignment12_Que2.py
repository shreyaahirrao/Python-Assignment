def Factors(a):
    for i in range(1, a+1):
        if a%i == 0:
            print(i, end=" ")

def main():
    No= int(input("Enter a Number:"))

    Factors(No)

if __name__ == "__main__":
    main()
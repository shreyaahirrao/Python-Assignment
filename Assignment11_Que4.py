def reverse(a):
    Rev = 0
    while a>0:
        Digit = a%10
        Rev = Rev * 10 + Digit
        a = a//10
    print("Reverse = ",Rev)

def main():
    No = int(input("Enter a number :"))

    reverse(No)

if __name__ == "__main__":
    main()
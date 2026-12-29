def Palindrome(a):
    temp = a
    Rev = 0
    while a>0:
        Digit = a % 10
        Rev = Rev * 10 + Digit
        a = a//10

    if temp == Rev:
        print("Palindrome")
    else:
        print("Not Palindrome")

def main():
    No = int(input("Enter a number :"))

    Palindrome(No)

if __name__ == "__main__":
    main()
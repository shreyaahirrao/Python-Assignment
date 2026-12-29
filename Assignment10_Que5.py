def Odd(a):
    Ans = 0
    for i in range(1, a+1, 2):

        print( i )

def main():
    No = int(input("Enter a number :"))

    Odd(No)

if __name__ == "__main__":
    main()
def Even(a):
    Ans = 0
    for i in range(2, a+1, 2):

        print( i )

def main():
    No = int(input("Enter a number :"))

    Even(No)

if __name__ == "__main__":
    main()
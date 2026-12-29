def count(a):
    Cnt = 0
    while a>0:
        a = a//10
        Cnt = Cnt + 1
    print("Count = ",Cnt)

def main():
    No = int(input("Enter a number :"))

    count(No)

if __name__ == "__main__":
    main()
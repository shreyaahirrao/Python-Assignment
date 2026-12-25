def Perfect(a):
    Ans = 0
    for i in range(1, a):
        if a % i == 0:
            Ans = Ans + i

    if Ans == a:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

def main():
    No = int(input("Enter a number: "))
    
    Perfect(No)

if __name__ == "__main__":
    main()
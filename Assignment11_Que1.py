def Prime(a):
    
    for i in range(2, a):
        if a%i == 0:    
            print( "Not a Prime Number" )
            break
    else:
            print("It is a Prime Number")

def main():
    No = int(input("Enter a number :"))

    Prime(No)

if __name__ == "__main__":
    main()
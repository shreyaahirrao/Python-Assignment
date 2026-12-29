def Area(a,b):
    area = a * b
    print("Area of a rectangle :",area)

def main():
    length = float(input("Enter length :"))
    width = float(input("Enter width :"))

    Area(length,width)

if __name__ == "__main__":
    main()
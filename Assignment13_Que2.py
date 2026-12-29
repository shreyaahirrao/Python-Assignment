def Area(r):
    area = 2*3.14*r*r
    print("Area of a circle :",area)

def main():
    Radius = float(input("Enter radius :"))

    Area(Radius)

if __name__ == "__main__":
    main()
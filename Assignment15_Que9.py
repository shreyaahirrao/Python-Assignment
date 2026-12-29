from functools import reduce

Numbers = list(map(int, input("Enter numbers: ").split()))

Product = reduce(lambda a, b: a * b, Numbers)

print("Product:", Product)
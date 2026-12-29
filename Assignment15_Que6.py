from functools import reduce

Numbers = list(map(int, input("Enter numbers: ").split()))

Minimum = reduce(lambda a, b: a if a < b else b, Numbers)

print("Minimum:", Minimum)
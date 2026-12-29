from functools import reduce

Numbers = list(map(int, input("Enter numbers: ").split()))

Addition = reduce(lambda a, b: a + b, Numbers)

print("Addition:", Addition)
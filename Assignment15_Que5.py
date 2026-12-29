from functools import reduce

Numbers = list(map(int, input("Enter numbers: ").split()))

Maximum = reduce(lambda a, b: a if a > b else b, Numbers)

print("Maximum:", Maximum)
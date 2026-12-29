Numbers = list(map(int, input("Enter numbers: ").split()))

Odd = list(filter(lambda a: a % 2 == 1, Numbers))

print("Odd numbers:", Odd)
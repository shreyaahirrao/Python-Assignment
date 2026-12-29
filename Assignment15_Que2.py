Numbers = list(map(int, input("Enter numbers: ").split()))

Even = list(filter(lambda a: a % 2 == 0, Numbers))

print("Even numbers:", Even)
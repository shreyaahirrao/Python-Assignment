Numbers = list(map(int, input("Enter numbers: ").split()))

Result = list(filter(lambda a: a % 3 == 0 and a % 5 == 0, Numbers))

print("Numbers divisible by 3 and 5:", Result)
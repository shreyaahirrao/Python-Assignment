Strings = input("Enter strings: ").split()

Result = list(filter(lambda a: len(a) > 5, Strings))

print("Strings:", Result)
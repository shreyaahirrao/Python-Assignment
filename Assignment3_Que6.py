import sys

a = input("Enter a value: ")

print("Data type:", type(a))
print("Memory address:", id(a))
print("Size in bytes:", sys.getsizeof(a))

a = input("Enter first string: ")
b = input("Enter second string: ")
print("Equal" if a.casefold() == b.casefold() else "Not equal")
numbers = [10, 20, 30, 40]
index = int(input("Enter index: "))
if 0 <= index < len(numbers):
    print("Deleted:", numbers.pop(index))
    print(numbers)
else:
    print("Invalid index")
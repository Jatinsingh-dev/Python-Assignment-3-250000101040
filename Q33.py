numbers = [10, 20, 30, 40]
value = int(input("Enter element to delete: "))
if value in numbers:
    numbers.remove(value)   # removes the first match
    print(numbers)
else:
    print("Element not found")
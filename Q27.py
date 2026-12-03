numbers = [10, 20, 30, 40, 50]
mid = len(numbers) // 2
print("First:", numbers[0])
print("Last:", numbers[-1])
if len(numbers) % 2 == 1:
    print("Middle:", numbers[mid])
else:
    print("Middle:", numbers[mid - 1], numbers[mid])
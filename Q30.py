numbers = [1, 2, 3, 4, 5, 6, 7]
even = 0
for n in numbers:
    if n % 2 == 0:
        even += 1
print("Even:", even)
print("Odd:", len(numbers) - even)
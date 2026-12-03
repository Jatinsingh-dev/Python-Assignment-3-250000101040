numbers = [45, 12, 89, 7, 89, 56]
unique = sorted(set(numbers))
if len(unique) >= 2:
    print("Second largest:", unique[-2])
else:
    print("No second-largest element")
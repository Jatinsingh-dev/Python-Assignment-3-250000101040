numbers = [1, 2, 3]

numbers.append(4)          # adds one element at the end
print("After append:", numbers)

numbers.extend([5, 6])     # adds each element of another list
print("After extend:", numbers)

numbers.insert(1, 10)      # adds 10 at index 1
print("After insert:", numbers)
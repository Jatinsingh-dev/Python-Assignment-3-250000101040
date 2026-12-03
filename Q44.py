original = [1, 2, 3]
assigned = original          # same list, second name
copied = original.copy()     # new list (shallow copy)

original.append(4)

print("Original:", original)   # [1, 2, 3, 4]
print("Assigned:", assigned)   # [1, 2, 3, 4]
print("Copied:", copied)       # [1, 2, 3]
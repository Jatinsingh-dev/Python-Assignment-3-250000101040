t = (10, 20, 30)

try:
    t[1] = 25
except TypeError as e:
    print("Error:", e)

new_t = t[:1] + (25,) + t[2:]
print("Original tuple:", t)
print("Modified tuple:", new_t)
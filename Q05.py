text = input("Enter a string: ").lower()
rev = ""
for ch in text:
    rev = ch + rev
print("Palindrome" if text == rev else "Not a palindrome")

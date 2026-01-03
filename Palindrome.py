# Read a string from the user
text = input("Enter a string: ")

# Convert the string to lowercase to ignore case differences
text = text.lower()

# Reverse the string using slicing
reversed_text = text[::-1]

# Check if original string is equal to reversed string
if text == reversed_text:
    print("The string is a palindrome")
else:
    print("The string is not a palindrome")

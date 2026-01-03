# Convert Roman to Integer
def roman_to_int(roman):
    values = {'I':1, 'V':5, 'X':10, 'L':50,
              'C':100, 'D':500, 'M':1000}
    total = 0
    
    for i in range(len(roman)):
        if i + 1 < len(roman) and values[roman[i]] < values[roman[i + 1]]:
            total -= values[roman[i]]
        else:
            total += values[roman[i]]
    return total


# Convert Integer to Roman
def int_to_roman(num):
    roman_map = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
    ]
    
    roman = ""
    
    for value, symbol in roman_map:
        while num >= value:
            roman += symbol
            num -= value
    
    return roman


# Input two Roman numbers
r1 = input("Enter first Roman number: ")
r2 = input("Enter second Roman number: ")

# Convert to integer
num1 = roman_to_int(r1)
num2 = roman_to_int(r2)

# Add the numbers
sum_value = num1 + num2

# Convert sum back to Roman
result = int_to_roman(sum_value)

print("Sum in Roman:", result)

def roman_to_int(roman):
    values = {
        'I': 1, 'V': 5, 'X': 10,
        'L': 50, 'C': 100,
        'D': 500, 'M': 1000
    }

    total = 0

    for i in range(len(roman)):
        if roman[i] not in values:
            print("Invalid Roman numeral!")
            return None

        if i + 1 < len(roman) and values[roman[i]] < values[roman[i + 1]]:
            total -= values[roman[i]]
        else:
            total += values[roman[i]]

    return total


roman_num = input("Enter Roman number: ").upper()
result = roman_to_int(roman_num)

if result is not None:
    print("Integer value:", result)

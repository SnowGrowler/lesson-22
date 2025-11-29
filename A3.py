def roman_to_int(s):
    """
    Converts a Roman numeral to its integer value.
    """
    roman_map = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    prev_value = 0
    for char in reversed(s.upper()):
        value = roman_map.get(char, 0)
        if value < prev_value:
            total -= value
        else:
            total += value
        prev_value = value
    return total


roman = input("Enter a Roman numeral: ")
integer = roman_to_int(roman)
print(f"The integer value of {roman} is {integer}")
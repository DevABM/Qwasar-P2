def int_to_roman(num):
    # Define the Roman numeral mappings
    val_map = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"),
        (1, "I")
    ]
    
    roman = ""
    for value, symbol in val_map:
        # Count how many times the symbol fits into num
        count = num // value
        roman += symbol * count
        num -= value * count  # Reduce num accordingly
    return roman

# Example usage
print(int_to_roman(14))  # Output: XIV
print(int_to_roman(79))  # Output: LXXIX
print(int_to_roman(1990))  # Output: MCMXC
print(int_to_roman(2008))  # Output: MMVIII

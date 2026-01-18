# Solution: Even or Odd
def even_or_odd(number):
    remainder = abs(number) % 2
    if remainder == 0:
        return "Even"
    return "Odd"


# Solution: Convert a Number to a String
def number_to_string(num):
    result = str(num)
    return result


# Solution: Remove String Spaces
def no_space(x):
    result = ""
    for char in x:
        if char != " ":
            result += char
    return result


# Solution: Vowel Count
def get_count(string):
    vowels = ["a", "e", "i", "o", "u"]
    total = 0

    for letter in string.lower():
        if letter in vowels:
            total += 1

    return total

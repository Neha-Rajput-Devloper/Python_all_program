def long_division(numerator, denominator, max_digits):
    """Perform long division to find the decimal expansion."""
    integer_part = numerator // denominator
    remainder = numerator % denominator
    decimal_part = ""
    remainders = {}

    while len(decimal_part) < max_digits and remainder not in remainders:
        remainders[remainder] = len(decimal_part)
        remainder *= 10
        decimal_part += str(remainder // denominator)
        remainder %= denominator

    if remainder in remainders:
        start = remainders[remainder]
        return f"{integer_part}.{decimal_part[:start]}({decimal_part[start:]})"
    else:
        return f"{integer_part}.{decimal_part}"

def calculate_reciprocal(n):
    """Calculate the reciprocal of 1/n."""
    return long_division(1, n, 50)

# Test the function with the given fractions
fractions = [19, 29, 39, 49, 59]
for n in fractions:
    result = calculate_reciprocal(n)
    print(f"1/{n} = {result}")

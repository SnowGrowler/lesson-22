def is_armstrong(number):

   # An n-digit number is an Armstrong number if the sum of its own digits each raised to the power n is equal to the number itself.

    num_str = str(number)
    num_len = len(num_str)
    sum_of_powers = sum(int(digit) ** num_len for digit in num_str)
    return sum_of_powers == number


num = int(input("Enter a number: "))
if is_armstrong(num):
    print(f"{num} is an Armstrong number.")
else:
    print(f"{num} is not an Armstrong number.")
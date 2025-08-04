number = int(input("Enter a number: "))
order = len(str(number))
sum_of_powers = 0
temp = number

while temp > 0:
    digit = temp % 10  # Get the last digit
    sum_of_powers += digit ** order  # Add the digit raised to the power of order
    temp //= 10  # Remove the last digit

# Step 6: Check if the sum equals the original number
if sum_of_powers == number:
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is not an Armstrong number.")

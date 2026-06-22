# Task 1
# Create a function to check if the number (num) is divisible by another number (divisor).
# Both num and divisor must be numeric.
# Return True if num is divisible by divisor, False otherwise.

def check_divisibility(num, divisor):
	if type(num) not in (int, float) or type(divisor) not in (int, float):
		print("Numerator and/or divisor is/are not numeric")
		return -1
	
	if num % divisor == 0:
		print ("Numerator is divisible by divisor")
		return True
	else:
		print ("Numerator is NOT divisible by divisor")
		return False
		

# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

#Task 2.1 - 10, 2
print(check_divisibility(10, 2))
# Result: Numerator is divisible by divisor
# True

#Task 2.2 - 7, 3
print(check_divisibility(7, 3))
# Result: Numerator is NOT divisible by divisor
# False


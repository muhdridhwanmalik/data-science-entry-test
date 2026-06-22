# Task 1
# Create a function that would swap the value of x and y using only x and y as variables.
# x and y must be numeric.
# Return -1 if x and y is not numeric, and
# print the swapped values if both x and y are numeric.

def swap(x, y):
	if type(x) not in (int, float) or type(y) not in (int, float):
		return -1
	# using type(x) to define data type of x and y as integer and float
	# if above conditions are not met, -1 is returned

	x, y = y, x
	# swapping position of values of x and y
	
	print(x, y)
	# print swapped values


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

# Task 2.1 - "Apple", 10
swap ("Apple", 10) # would return -1 as "Apple" is a string and not an integer or float

# Task 2.2 - 9, 17
swap (9, 17) # both values are integers, values are succcessfully swapped.

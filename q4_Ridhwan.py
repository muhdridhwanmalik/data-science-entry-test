# Task 1
# Create a function that reverses a given string (s).
# s must be a string.
# Return the reversed string.

def string_reverse(s):
	if type(s) != str:
        	return -1
	#if condition - if s is not a string, -1 is returned.
    	result = ""
	#if condition - result has no output

    	i = len(s) - 1
	#pointing index to the last position in the string

    	while i >= 0:
        	result = result + s[i]
        	i -= 1
	#while loop for i value is at least 0, where for every descending i, result will output the 	letters of the string from the back

    	return result


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"

# Task 2.1 - "Hello World"
print(string_reverse("Hello World"))

# Task 2.2 - "Python"
print(string_reverse("Python"))

# Task 1
# Create a function that updates a dictionary (dct) with a new key-value pair.
# If the key already exists in dct, print the original value, then update its value.
# Return the updated dictionary.


def update_dict(dct, key, value):
	if key in dct:
	#check if key is in dictionary
		print("Original value:", dct[key])
		#if key is present, print  "Original value:", with original value
    	dct[key] = value
	# assign key with new value in function
    	return dct
	# return dictionary

# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

# Task 2.1 - {}, "name", "Alice"
print(update_dict({}, "name", "Alice"))
# no existing key of name, hence output would be {'name': 'Alice'}

# Task 2.2 - {"age": 25}, "age", 26
print(update_dict({"age": 25}, "age", 26))
# existing key of age present, hence output would be Original value: 25
# {'age': 26}


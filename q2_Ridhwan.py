#Task 1
# Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them 
# with another value (replace_val).
# lst must be a list.
# Return the modified list.



def find_and_replace(lst, find_val, replace_val):
	if type(lst) != list:
		print("lst is not a list")
		return -1

	# if condition to set parameters that if lst is not a list, string "1st is not a list" will output to 		indicate reason and -1 to stop the function.

    	for i in range(len(lst)):
        	if lst[i] == find_val:
            		lst[i] = replace_val

	# Index tracking - len() used to determine how many indexes are there. range() cycles through the indexes. if 	index contains same value as find_value, the indexed value is replaced by new value.
    	
    	return lst
	# Return modified list
    	

# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"

# - [1, 2, 3, 4, 2, 2], 2, 5

find_and_replace([1, 2, 3, 4, 2, 2], 2, 5)
# Projected answer: [1, 5, 3, 4, 5, 5]

find_and_replace(["apple", "banana", "apple"], "apple", "orange")
# Projected answer: ["orange", "banana", "orange"]
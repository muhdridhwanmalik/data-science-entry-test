# Task 1
# Create a function that finds the first negative number in a list (lst).
# Return the first negative number if found, otherwise return "No negatives".
# Use a while loop to implement this.


def find_first_negative(lst):

	i = 0
	# setting index = 0
   
	while i < len(lst):
	# while loop - where i has to be lesser than length of list
		if lst[i] < 0:
		# if value in the indexed position less than zero
			return lst[i]
			# return the negative value
		i += 1
		# move to next index

    	return "Negative number does not exist"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]

# Task 2.1 - [3, 5, -1, 7, -2, 8] 
print(find_first_negative([3, 5, -1, 7, -2, 8]))
# -1 

# Task 2.2 - [2, 10, 7, 0] 
print(find_first_negative([2, 10, 7, 0]))
# "Negative number does not exist" 



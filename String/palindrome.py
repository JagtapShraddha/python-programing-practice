# This file is: String/palindrome.py
# The comments below explain the purpose of each section or statement.
# Define the palindrome function with the behavior implemented below.
def palindrome(str):
	# Assign or update the value stored in str2.
	str2 = str[::-1]
	# Run the block below only when this condition is true.
	if str == str2:
		# Return the resulting value and exit this function.
		return True
	# Run this block when all preceding conditions were false.
	else:
		# Return the resulting value and exit this function.
		return False
		
		
# Display the value or message to the console.
print(palindrome("hello"))

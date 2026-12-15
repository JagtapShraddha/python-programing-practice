# This file is: count_vowel.py
# The comments below explain the purpose of each section or statement.
# Define the count_vowel function with the behavior implemented below.
def count_vowel(str):
    # Assign or update the value stored in count.
    count = 0
    # Repeat the following block for each value produced by the iterable.
    for char in str:
        # Run the block below only when this condition is true.
        if char in 'aeiou':
            # Assign or update the value stored in count.
            count+=1
    # Return the resulting value and exit this function.
    return count
    

# Display the value or message to the console.
print(count_vowel("shraddha"))

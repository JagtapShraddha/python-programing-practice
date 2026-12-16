# Start with the list of numbers to search.
arr = [2, 5, 1, 8, 3, 9, 4]

# i keeps track of the current position in the list.
i = 0

# Track the largest and second-largest values found so far.
max = float('-inf')
secondmax = float('-inf')

# Visit each element in the list.
while i < len(arr):
    # Process only values that could become the second largest.
    if arr[i] > secondmax:
        # If this value is larger than the current maximum, shift the old maximum down.
        if arr[i] > max:
            secondmax = max
            max = arr[i]
        # Otherwise, update the second maximum if this value is larger than it.
        elif arr[i] < max:
            secondmax = arr[i]

    # Move to the next element.
    i += 1

# Print the second-largest unique value found.
print("Second largest unique element is:", secondmax)
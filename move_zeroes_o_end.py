# Start with an array containing both non-zero and zero values.
arr = [1, 2, 0, 4, 0, 5, 0, 6]

# i points to the position being checked, and j searches for a non-zero value.
i = 0
j = 0

# Continue until both pointers reach the end of the array.
while i < len(arr) and j < len(arr):
    # If the value at i is already non-zero, move both pointers forward.
    if arr[i] != 0:
        i += 1
        j += 1
    else:
        # Move j forward until it finds a non-zero value or reaches the end.
        while j < len(arr) and arr[j] == 0:
            j += 1
        # Swap the zero at i with the non-zero value at j.
        if j < len(arr):
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j += 1
        


# Display the array with all zeroes moved to the end.
print(arr)